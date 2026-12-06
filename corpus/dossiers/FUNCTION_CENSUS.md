# EAC Function Census — Every Export + Import + TLS Callback

Generated: 2026-11-23 12:36:07

Byte-verified from each PE's directory tables (pefile).
This is the complete function-surface the PE header describes;
static functions inside the .text that aren't exported don't
appear here (there is no PDB).

## Summary

| binary | entry VA | exports | imports | delay-imports | TLS cb | resources |
|---|---|---:|---:|---:|---:|---:|
| adll | `0x1800545aa` | 5 | 31 | 0 | 0 | no |
| bdll | `0x18000a9ee` | 5 | 0 | 0 | 0 | no |
| driver | `0x14027c438` | 0 | 1 | 0 | 0 | yes |
| eossdk | `0x181a6d9f0` | 1086 | 536 | 18 | 2 | yes |
| launcher | `0x1402a37c0` | 0 | 419 | 0 | 0 | yes |
| svc | `0x483840` | 0 | 245 | 0 | 0 | yes |
| **TOTAL** | — | **1096** | **1232** | **18** | — | — |

## adll

- Image base: `0x180000000`
- Entry point VA: `0x1800545aa` (file offset `0x539aa`)
- Machine: `0x8664` (x64)
- Characteristics: `0x2022`
- DllCharacteristics: `0x160`
- SizeOfCode: `0x1cb600`
- Directories present: export=True, import=True, delay=False, tls=False, debug=True, load_config=False, resources=False

### Exports (5)

| ord | name | VA | forwarder |
|---:|---|---|---|
| 1 | `a` | `0x1800c7837` |  |
| 2 | `b` | `0x1800c7892` |  |
| 3 | `c` | `0x1800c78c1` |  |
| 4 | `d` | `0x18002ddb2` |  |
| 5 | `e` | `0x1800c78f3` |  |

### Imports

#### `ADVAPI32.dll` (7 imports)

| hint | name / ordinal |
|---:|---|
| 101 | `CloseServiceHandle` |
| 106 | `ControlService` |
| 529 | `OpenSCManagerW` |
| 531 | `OpenServiceW` |
| 581 | `QueryServiceConfigW` |
| 586 | `QueryServiceStatus` |
| 757 | `StartServiceW` |

#### `KERNEL32.dll` (24 imports)

| hint | name / ordinal |
|---:|---|
| 157 | `CloseHandle` |
| 217 | `CreateEventW` |
| 271 | `CreateThread` |
| 310 | `DeleteFileW` |
| 615 | `GetExitCodeProcess` |
| 653 | `GetLastError` |
| 657 | `GetLocaleInfoW` |
| 677 | `GetModuleHandleW` |
| 740 | `GetProcessHeap` |
| 794 | `GetSystemTimeAsFileTime` |
| 809 | `GetTempPathW` |
| 892 | `HeapAlloc` |
| 896 | `HeapFree` |
| 1015 | `LoadLibraryW` |
| 1042 | `MapViewOfFile` |
| 1075 | `OpenEventW` |
| 1079 | `OpenFileMappingW` |
| 1087 | `OpenProcess` |
| 1098 | `OutputDebugStringA` |
| 1370 | `SetEnvironmentVariableW` |
| 1372 | `SetEvent` |
| 1534 | `UnmapViewOfFile` |
| 1573 | `WaitForSingleObject` |
| 1574 | `WaitForSingleObjectEx` |

## bdll

- Image base: `0x180000000`
- Entry point VA: `0x18000a9ee` (file offset `0x9dee`)
- Machine: `0x8664` (x64)
- Characteristics: `0x2022`
- DllCharacteristics: `0x160`
- SizeOfCode: `0x1692c00`
- Directories present: export=True, import=False, delay=False, tls=False, debug=True, load_config=False, resources=False

### Exports (5)

| ord | name | VA | forwarder |
|---:|---|---|---|
| 1 | `ordinal_1` | `0x18004fea3` |  |
| 2 | `ordinal_2` | `0x18022de30` |  |
| 3 | `ordinal_3` | `0x18030a0e0` |  |
| 4 | `ordinal_4` | `0x18004fce2` |  |
| 5 | `ordinal_5` | `0x1802f2760` |  |

### Imports

_(no import directory)_

## driver

- Image base: `0x140000000`
- Entry point VA: `0x14027c438` (file offset `0x27b838`)
- Machine: `0x8664` (x64)
- Characteristics: `0x22`
- DllCharacteristics: `0x1e0`
- SizeOfCode: `0x2b3c600`
- Directories present: export=False, import=True, delay=False, tls=False, debug=True, load_config=True, resources=True

### Exports

_(none)_

### Imports

#### `FLTMGR.SYS` (1 imports)

| hint | name / ordinal |
|---:|---|
| 178 | `FltRegisterFilter` |

## eossdk

- Image base: `0x180000000`
- Entry point VA: `0x181a6d9f0` (file offset `0x1a6cdf0`)
- Machine: `0x8664` (x64)
- Characteristics: `0x2022`
- DllCharacteristics: `0x160`
- SizeOfCode: `0x1a75c00`
- Directories present: export=True, import=True, delay=True, tls=True, debug=True, load_config=True, resources=True

### TLS callbacks (2)

- `0x181a6d630`
- `0x181a6dd40`

### Exports (1086)

| ord | name | VA | forwarder |
|---:|---|---|---|
| 1 | `EOS_Achievements_AddNotifyAchievementsUnlocked` | `0x180e74b70` |  |
| 2 | `EOS_Achievements_AddNotifyAchievementsUnlockedV2` | `0x180e74850` |  |
| 3 | `EOS_Achievements_CopyAchievementDefinitionByAchievementId` | `0x180e749b0` |  |
| 4 | `EOS_Achievements_CopyAchievementDefinitionByIndex` | `0x180e74940` |  |
| 5 | `EOS_Achievements_CopyAchievementDefinitionV2ByAchievementId` | `0x180e74510` |  |
| 6 | `EOS_Achievements_CopyAchievementDefinitionV2ByIndex` | `0x180e744a0` |  |
| 7 | `EOS_Achievements_CopyPlayerAchievementByAchievementId` | `0x180e74720` |  |
| 8 | `EOS_Achievements_CopyPlayerAchievementByIndex` | `0x180e746b0` |  |
| 9 | `EOS_Achievements_CopyUnlockedAchievementByAchievementId` | `0x180e74b00` |  |
| 10 | `EOS_Achievements_CopyUnlockedAchievementByIndex` | `0x180e74a90` |  |
| 11 | `EOS_Achievements_DefinitionV2_Release` | `0x1809e6150` |  |
| 12 | `EOS_Achievements_Definition_Release` | `0x1809e6320` |  |
| 13 | `EOS_Achievements_GetAchievementDefinitionCount` | `0x180e74430` |  |
| 14 | `EOS_Achievements_GetPlayerAchievementCount` | `0x180e74640` |  |
| 15 | `EOS_Achievements_GetUnlockedAchievementCount` | `0x180e74a20` |  |
| 16 | `EOS_Achievements_PlayerAchievement_Release` | `0x1809e6010` |  |
| 17 | `EOS_Achievements_QueryDefinitions` | `0x180e74370` |  |
| 18 | `EOS_Achievements_QueryPlayerAchievements` | `0x180e74580` |  |
| 19 | `EOS_Achievements_RemoveNotifyAchievementsUnlocked` | `0x180e748e0` |  |
| 20 | `EOS_Achievements_UnlockAchievements` | `0x180e74790` |  |
| 21 | `EOS_Achievements_UnlockedAchievement_Release` | `0x1809e64a0` |  |
| 22 | `EOS_ActiveSession_CopyInfo` | `0x180e97e20` |  |
| 23 | `EOS_ActiveSession_GetRegisteredPlayerByIndex` | `0x180e97f00` |  |
| 24 | `EOS_ActiveSession_GetRegisteredPlayerCount` | `0x180e97e90` |  |
| 25 | `EOS_ActiveSession_Info_Release` | `0x1813efe30` |  |
| 26 | `EOS_ActiveSession_Release` | `0x1810412e0` |  |
| 27 | `EOS_AntiCheatClient_AddExternalIntegrityCatalog` | `0x180e75410` |  |
| 28 | `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` | `0x180e74f40` |  |
| 29 | `EOS_AntiCheatClient_AddNotifyMessageToPeer` | `0x180e74cd0` |  |
| 30 | `EOS_AntiCheatClient_AddNotifyMessageToServer` | `0x180e74c00` |  |
| 31 | `EOS_AntiCheatClient_AddNotifyPeerActionRequired` | `0x180e74da0` |  |
| 32 | `EOS_AntiCheatClient_AddNotifyPeerAuthStatusChanged` | `0x180e74e70` |  |
| 33 | `EOS_AntiCheatClient_BeginSession` | `0x180e75010` |  |
| 34 | `EOS_AntiCheatClient_EndSession` | `0x180e75080` |  |
| 35 | `EOS_AntiCheatClient_GetModuleBuildId` | `0x180e75240` |  |
| 36 | `EOS_AntiCheatClient_GetPersistentSetting` | `0x180e75330` |  |
| 37 | `EOS_AntiCheatClient_GetProtectMessageOutputLength` | `0x180e754f0` |  |
| 38 | `EOS_AntiCheatClient_GetSystemConfig` | `0x180e75160` |  |
| 39 | `EOS_AntiCheatClient_GetSystemRequirementStatus` | `0x180e752b0` |  |
| 40 | `EOS_AntiCheatClient_PollStatus` | `0x180e750f0` |  |
| 41 | `EOS_AntiCheatClient_ProtectMessage` | `0x180e75560` |  |
| 42 | `EOS_AntiCheatClient_ReceiveMessageFromPeer` | `0x180e75740` |  |
| 43 | `EOS_AntiCheatClient_ReceiveMessageFromServer` | `0x180e75480` |  |
| 44 | `EOS_AntiCheatClient_RegisterPeer` | `0x180e75660` |  |
| 45 | `EOS_AntiCheatClient_RemoveNotifyClientIntegrityViolated` | `0x180e74fb0` |  |
| 46 | `EOS_AntiCheatClient_RemoveNotifyMessageToPeer` | `0x180e74d40` |  |
| 47 | `EOS_AntiCheatClient_RemoveNotifyMessageToServer` | `0x180e74c70` |  |
| 48 | `EOS_AntiCheatClient_RemoveNotifyPeerActionRequired` | `0x180e74e10` |  |
| 49 | `EOS_AntiCheatClient_RemoveNotifyPeerAuthStatusChanged` | `0x180e74ee0` |  |
| 50 | `EOS_AntiCheatClient_Reserved02` | `0x180e751d0` |  |
| 51 | `EOS_AntiCheatClient_SetPersistentSetting` | `0x180e753a0` |  |
| 52 | `EOS_AntiCheatClient_UnprotectMessage` | `0x180e755e0` |  |
| 53 | `EOS_AntiCheatClient_UnregisterPeer` | `0x180e756d0` |  |
| 54 | `EOS_AntiCheatServer_AddNotifyClientActionRequired` | `0x180e75880` |  |
| 55 | `EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged` | `0x180e75950` |  |
| 56 | `EOS_AntiCheatServer_AddNotifyMessageToClient` | `0x180e757b0` |  |
| 57 | `EOS_AntiCheatServer_BeginSession` | `0x180e75a20` |  |
| 58 | `EOS_AntiCheatServer_EndSession` | `0x180e75a90` |  |
| 59 | `EOS_AntiCheatServer_GetProtectMessageOutputLength` | `0x180e75da0` |  |
| 60 | `EOS_AntiCheatServer_LogEvent` | `0x180e75f70` |  |
| 61 | `EOS_AntiCheatServer_LogGameRoundEnd` | `0x180e76050` |  |
| 62 | `EOS_AntiCheatServer_LogGameRoundStart` | `0x180e75fe0` |  |
| 63 | `EOS_AntiCheatServer_LogPlayerDespawn` | `0x180e76130` |  |
| 64 | `EOS_AntiCheatServer_LogPlayerRevive` | `0x180e761a0` |  |
| 65 | `EOS_AntiCheatServer_LogPlayerSpawn` | `0x180e760c0` |  |
| 66 | `EOS_AntiCheatServer_LogPlayerTakeDamage` | `0x180e76360` |  |
| 67 | `EOS_AntiCheatServer_LogPlayerTick` | `0x180e76210` |  |
| 68 | `EOS_AntiCheatServer_LogPlayerUseAbility` | `0x180e762f0` |  |
| 69 | `EOS_AntiCheatServer_LogPlayerUseWeapon` | `0x180e76280` |  |
| 70 | `EOS_AntiCheatServer_ProtectMessage` | `0x180e75e10` |  |
| 71 | `EOS_AntiCheatServer_ReceiveMessageFromClient` | `0x180e75be0` |  |
| 72 | `EOS_AntiCheatServer_RegisterClient` | `0x180e75b00` |  |
| 73 | `EOS_AntiCheatServer_RegisterEvent` | `0x180e75f00` |  |
| 74 | `EOS_AntiCheatServer_RemoveNotifyClientActionRequired` | `0x180e758f0` |  |
| 75 | `EOS_AntiCheatServer_RemoveNotifyClientAuthStatusChanged` | `0x180e759c0` |  |
| 76 | `EOS_AntiCheatServer_RemoveNotifyMessageToClient` | `0x180e75820` |  |
| 77 | `EOS_AntiCheatServer_SetClientDetails` | `0x180e75c50` |  |
| 78 | `EOS_AntiCheatServer_SetClientNetworkState` | `0x180e75d30` |  |
| 79 | `EOS_AntiCheatServer_SetGameSessionId` | `0x180e75cc0` |  |
| 80 | `EOS_AntiCheatServer_UnprotectMessage` | `0x180e75e80` |  |
| 81 | `EOS_AntiCheatServer_UnregisterClient` | `0x180e75b70` |  |
| 82 | `EOS_Audio_CreateNewInputStream` | `0x1818c32f0` |  |
| 83 | `EOS_Audio_CreateNewOutputStream` | `0x1818c3f00` |  |
| 84 | `EOS_Audio_DestroyInputStream` | `0x1818c3bd0` |  |
| 85 | `EOS_Audio_DestroyOutputStream` | `0x1818c3fb0` |  |
| 86 | `EOS_Audio_EnableCommunicationsModeOutputDevices` | `0x1818c3180` |  |
| 87 | `EOS_Audio_GetInputDeviceInfo` | `0x1818c30f0` |  |
| 88 | `EOS_Audio_GetInputStreamInfo` | `0x1818c3c70` |  |
| 89 | `EOS_Audio_GetOutputDeviceInfo` | `0x1818c3260` |  |
| 90 | `EOS_Audio_GetOutputStreamInfo` | `0x1818c4010` |  |
| 91 | `EOS_Audio_IsInputStreamDeviceDisconnected` | `0x1818c3e20` |  |
| 92 | `EOS_Audio_IsInputStreamSilent` | `0x1818c3de0` |  |
| 93 | `EOS_Audio_QueryInputDevices` | `0x1818c2fc0` |  |
| 94 | `EOS_Audio_QueryOutputDevices` | `0x1818c31e0` |  |
| 95 | `EOS_Audio_RegisterUser` | `0x1818c2b60` |  |
| 96 | `EOS_Audio_RemoveNotifyDevicesChanged` | `0x1818c2b00` |  |
| 97 | `EOS_Audio_SetFeatureEnabledForInputStream` | `0x1818c3e60` |  |
| 98 | `EOS_Audio_SetNotifyDevicesChanged` | `0x1818c2640` |  |
| 99 | `EOS_Audio_StartInputStream` | `0x1818c3d10` |  |
| 100 | `EOS_Audio_StartOutputStream` | `0x1818c40c0` |  |
| 101 | `EOS_Audio_StopInputStream` | `0x1818c3d80` |  |
| 102 | `EOS_Audio_StopOutputStream` | `0x1818c4130` |  |
| 103 | `EOS_Audio_UnregisterUser` | `0x1818c2d90` |  |
| 104 | `EOS_Auth_AddNotifyLoginStatusChanged` | `0x180e76da0` |  |
| 105 | `EOS_Auth_CancelLogin` | `0x180e764b0` |  |
| 106 | `EOS_Auth_CopyIdToken` | `0x180e76a20` |  |
| 107 | `EOS_Auth_CopyUserAuthToken` | `0x180e769b0` |  |
| 108 | `EOS_Auth_DeletePersistentAuth` | `0x180e76700` |  |
| 109 | `EOS_Auth_GetAccessTokenRefreshThreshold` | `0x180e76f70` |  |
| 110 | `EOS_Auth_GetLoggedInAccountByIndex` | `0x180e768e0` |  |
| 111 | `EOS_Auth_GetLoggedInAccountsCount` | `0x180e76880` |  |
| 112 | `EOS_Auth_GetLoginStatus` | `0x180e76940` |  |
| 113 | `EOS_Auth_GetMergedAccountByIndex` | `0x180e76d30` |  |
| 114 | `EOS_Auth_GetMergedAccountsCount` | `0x180e76cc0` |  |
| 115 | `EOS_Auth_GetSelectedAccountId` | `0x180e76c50` |  |
| 116 | `EOS_Auth_IdToken_Release` | `0x180a8ba30` |  |
| 117 | `EOS_Auth_LinkAccount` | `0x180e76630` |  |
| 118 | `EOS_Auth_Login` | `0x180e763d0` |  |
| 119 | `EOS_Auth_Logout` | `0x180e76570` |  |
| 120 | `EOS_Auth_QueryIdToken` | `0x180e76a90` |  |
| 121 | `EOS_Auth_RemoveNotifyLoginStatusChanged` | `0x180e76e30` |  |
| 122 | `EOS_Auth_SetAccessTokenRefreshThreshold` | `0x180e76f00` |  |
| 123 | `EOS_Auth_SetRevokeBehavior` | `0x180e76e90` |  |
| 124 | `EOS_Auth_Token_Release` | `0x180a8b950` |  |
| 125 | `EOS_Auth_VerifyIdToken` | `0x180e76b50` |  |
| 126 | `EOS_Auth_VerifyUserAuth` | `0x180e767c0` |  |
| 127 | `EOS_BeginScopeEvent` | `0x180bf2ab0` |  |
| 128 | `EOS_BroadcastAudio_CreateNewInputStream` | `0x1818c4190` |  |
| 129 | `EOS_BroadcastAudio_CreateNewOutputStream` | `0x1818c5870` |  |
| 130 | `EOS_BroadcastAudio_DestroyInputStream` | `0x1818c52a0` |  |
| 131 | `EOS_BroadcastAudio_DestroyOutputStream` | `0x1818c5c70` |  |
| 132 | `EOS_BroadcastAudio_GetCurrentGainLevel` | `0x1818c54a0` |  |
| 133 | `EOS_BroadcastAudio_GetCurrentMicAmplitude` | `0x1818c5400` |  |
| 134 | `EOS_BroadcastAudio_GetInputStreamInfo` | `0x1818c5540` |  |
| 135 | `EOS_BroadcastAudio_GetOutputStreamInfo` | `0x1818c5e20` |  |
| 136 | `EOS_BroadcastAudio_PushPacketToOutputStream` | `0x1818c5cd0` |  |
| 137 | `EOS_BroadcastAudio_SetEncoderSettings` | `0x1818c5300` |  |
| 138 | `EOS_BroadcastAudio_SetMicProcessingSettings` | `0x1818c5390` |  |
| 139 | `EOS_BroadcastAudio_StartInputStream` | `0x1818c5690` |  |
| 140 | `EOS_BroadcastAudio_StartOutputStream` | `0x1818c5ed0` |  |
| 141 | `EOS_BroadcastAudio_StopInputStream` | `0x1818c57d0` |  |
| 142 | `EOS_BroadcastAudio_StopOutputStream` | `0x1818c6120` |  |
| 143 | `EOS_ByteArray_ToString` | `0x180bed3d0` |  |
| 144 | `EOS_Connect_AddNotifyAuthExpiration` | `0x180e77ba0` |  |
| 145 | `EOS_Connect_AddNotifyClientAuthTokenGenerated` | `0x180e77ff0` |  |
| 146 | `EOS_Connect_AddNotifyExchangeTokenStateChanged` | `0x180e78280` |  |
| 147 | `EOS_Connect_AddNotifyLoginStatusChanged` | `0x180e77c90` |  |
| 148 | `EOS_Connect_CopyExchangeToken` | `0x180e781a0` |  |
| 149 | `EOS_Connect_CopyIdToken` | `0x180e77d80` |  |
| 150 | `EOS_Connect_CopyProductUserExternalAccountByAccountId` | `0x180e77990` |  |
| 151 | `EOS_Connect_CopyProductUserExternalAccountByAccountType` | `0x180e77920` |  |
| 152 | `EOS_Connect_CopyProductUserExternalAccountByIndex` | `0x180e778b0` |  |
| 153 | `EOS_Connect_CopyProductUserInfo` | `0x180e77a00` |  |
| 154 | `EOS_Connect_CreateDeviceId` | `0x180e773a0` |  |
| 155 | `EOS_Connect_CreateUser` | `0x180e77160` |  |
| 156 | `EOS_Connect_DeleteDeviceId` | `0x180e77460` |  |
| 157 | `EOS_Connect_ExchangeToken_Release` | `0x180ae4640` |  |
| 158 | `EOS_Connect_ExecuteWithOverriddenTokens` | `0x180e78370` |  |
| 159 | `EOS_Connect_ExternalAccountInfo_Release` | `0x180ae45e0` |  |
| 160 | `EOS_Connect_GetClientAuthTokenAsString` | `0x180e77f70` |  |
| 161 | `EOS_Connect_GetExternalAccountMapping` | `0x180e77760` |  |
| 162 | `EOS_Connect_GetLoggedInUserByIndex` | `0x180e77ad0` |  |
| 163 | `EOS_Connect_GetLoggedInUsersCount` | `0x180e77a70` |  |
| 164 | `EOS_Connect_GetLoginStatus` | `0x180e77b30` |  |
| 165 | `EOS_Connect_GetProductUserExternalAccountCount` | `0x180e77840` |  |
| 166 | `EOS_Connect_GetProductUserIdMapping` | `0x180e777d0` |  |
| 167 | `EOS_Connect_GetUserAuthTokenAsString` | `0x180e77ef0` |  |
| 168 | `EOS_Connect_IdToken_Release` | `0x180a8ba30` |  |
| 169 | `EOS_Connect_LinkAccount` | `0x180e77220` |  |
| 170 | `EOS_Connect_Login` | `0x180e76fe0` |  |
| 171 | `EOS_Connect_Logout` | `0x180e770a0` |  |
| 172 | `EOS_Connect_QueryExternalAccountMappings` | `0x180e775e0` |  |
| 173 | `EOS_Connect_QueryProductUserIdMappings` | `0x180e776a0` |  |
| 174 | `EOS_Connect_RemoveExchangeToken` | `0x180e78210` |  |
| 175 | `EOS_Connect_RemoveNotifyAuthExpiration` | `0x180e77c30` |  |
| 176 | `EOS_Connect_RemoveNotifyClientAuthTokenGenerated` | `0x180e78080` |  |
| 177 | `EOS_Connect_RemoveNotifyExchangeTokenStateChanged` | `0x180e78310` |  |
| 178 | `EOS_Connect_RemoveNotifyLoginStatusChanged` | `0x180e77d20` |  |
| 179 | `EOS_Connect_RequestExchangeToken` | `0x180e780e0` |  |
| 180 | `EOS_Connect_TransferDeviceIdAccount` | `0x180e77520` |  |
| 181 | `EOS_Connect_UnlinkAccount` | `0x180e772e0` |  |
| 182 | `EOS_Connect_VerifyIdToken` | `0x180e77df0` |  |
| 183 | `EOS_ContinuanceToken_ToString` | `0x18112cfd0` |  |
| 184 | `EOS_CustomInvites_AcceptRequestToJoin` | `0x180e78df0` |  |
| 185 | `EOS_CustomInvites_AddNotifyCustomInviteAccepted` | `0x180e78630` |  |
| 186 | `EOS_CustomInvites_AddNotifyCustomInviteReceived` | `0x180e78540` |  |
| 187 | `EOS_CustomInvites_AddNotifyCustomInviteRejected` | `0x180e78720` |  |
| 188 | `EOS_CustomInvites_AddNotifyRequestToJoinAccepted` | `0x180e78c10` |  |
| 189 | `EOS_CustomInvites_AddNotifyRequestToJoinReceived` | `0x180e78a30` |  |
| 190 | `EOS_CustomInvites_AddNotifyRequestToJoinRejected` | `0x180e78d00` |  |
| 191 | `EOS_CustomInvites_AddNotifyRequestToJoinResponseReceived` | `0x180e78940` |  |
| 192 | `EOS_CustomInvites_AddNotifySendCustomNativeInviteRequested` | `0x180e78b20` |  |
| 193 | `EOS_CustomInvites_DisableRequestToJoin` | `0x180e78f70` |  |
| 194 | `EOS_CustomInvites_FinalizeInvite` | `0x180e78810` |  |
| 195 | `EOS_CustomInvites_RejectRequestToJoin` | `0x180e78eb0` |  |
| 196 | `EOS_CustomInvites_RemoveNotifyCustomInviteAccepted` | `0x180e786c0` |  |
| 197 | `EOS_CustomInvites_RemoveNotifyCustomInviteReceived` | `0x180e785d0` |  |
| 198 | `EOS_CustomInvites_RemoveNotifyCustomInviteRejected` | `0x180e787b0` |  |
| 199 | `EOS_CustomInvites_RemoveNotifyRequestToJoinAccepted` | `0x180e78ca0` |  |
| 200 | `EOS_CustomInvites_RemoveNotifyRequestToJoinReceived` | `0x180e78ac0` |  |
| 201 | `EOS_CustomInvites_RemoveNotifyRequestToJoinRejected` | `0x180e78d90` |  |
| 202 | `EOS_CustomInvites_RemoveNotifyRequestToJoinResponseReceived` | `0x180e789d0` |  |
| 203 | `EOS_CustomInvites_RemoveNotifySendCustomNativeInviteRequested` | `0x180e78bb0` |  |
| 204 | `EOS_CustomInvites_SendCustomInvite` | `0x180e78470` |  |
| 205 | `EOS_CustomInvites_SendRequestToJoin` | `0x180e78880` |  |
| 206 | `EOS_CustomInvites_SetCustomInvite` | `0x180e78400` |  |
| 207 | `EOS_EApplicationStatus_ToString` | `0x180bed4b0` |  |
| 208 | `EOS_ENetworkStatus_ToString` | `0x180bed4f0` |  |
| 209 | `EOS_EResult_IsOperationComplete` | `0x180bed3a0` |  |
| 210 | `EOS_EResult_ToString` | `0x180beba70` |  |
| 211 | `EOS_EULATracking_AddNotifyUserAgreementStatusUpdate` | `0x180e7a690` |  |
| 212 | `EOS_EULATracking_QueryUserAgreementStatus` | `0x180e7a5c0` |  |
| 213 | `EOS_EULATracking_RemoveNotifyUserAgreementStatusUpdate` | `0x180e7a720` |  |
| 214 | `EOS_Ecom_CatalogItem_Release` | `0x180b77e50` |  |
| 215 | `EOS_Ecom_CatalogOffer_Release` | `0x180b77d60` |  |
| 216 | `EOS_Ecom_CatalogRelease_Release` | `0x180b77f60` |  |
| 217 | `EOS_Ecom_Checkout` | `0x180e79480` |  |
| 218 | `EOS_Ecom_CopyEntitlementById` | `0x180e799b0` |  |
| 219 | `EOS_Ecom_CopyEntitlementByIndex` | `0x180e798d0` |  |
| 220 | `EOS_Ecom_CopyEntitlementByNameAndIndex` | `0x180e79940` |  |
| 221 | `EOS_Ecom_CopyItemById` | `0x180e79c50` |  |
| 222 | `EOS_Ecom_CopyItemImageInfoByIndex` | `0x180e79e10` |  |
| 223 | `EOS_Ecom_CopyItemReleaseByIndex` | `0x180e79ef0` |  |
| 224 | `EOS_Ecom_CopyLastRedeemEntitlementsResultByIndex` | `0x180e79780` |  |
| 225 | `EOS_Ecom_CopyLastRedeemedEntitlementByIndex` | `0x180e796a0` |  |
| 226 | `EOS_Ecom_CopyOfferById` | `0x180e79b00` |  |
| 227 | `EOS_Ecom_CopyOfferByIndex` | `0x180e79a90` |  |
| 228 | `EOS_Ecom_CopyOfferImageInfoByIndex` | `0x180e79d30` |  |
| 229 | `EOS_Ecom_CopyOfferItemByIndex` | `0x180e79be0` |  |
| 230 | `EOS_Ecom_CopyTransactionById` | `0x180e7a040` |  |
| 231 | `EOS_Ecom_CopyTransactionByIndex` | `0x180e79fd0` |  |
| 232 | `EOS_Ecom_Entitlement_Release` | `0x180b77cd0` |  |
| 233 | `EOS_Ecom_GetEntitlementsByNameCount` | `0x180e79860` |  |
| 234 | `EOS_Ecom_GetEntitlementsCount` | `0x180e797f0` |  |
| 235 | `EOS_Ecom_GetItemImageInfoCount` | `0x180e79da0` |  |
| 236 | `EOS_Ecom_GetItemReleaseCount` | `0x180e79e80` |  |
| 237 | `EOS_Ecom_GetLastRedeemEntitlementsResultCount` | `0x180e79710` |  |
| 238 | `EOS_Ecom_GetLastRedeemedEntitlementsCount` | `0x180e79630` |  |
| 239 | `EOS_Ecom_GetOfferCount` | `0x180e79a20` |  |
| 240 | `EOS_Ecom_GetOfferImageInfoCount` | `0x180e79cc0` |  |
| 241 | `EOS_Ecom_GetOfferItemCount` | `0x180e79b70` |  |
| 242 | `EOS_Ecom_GetTransactionCount` | `0x180e79f60` |  |
| 243 | `EOS_Ecom_KeyImageInfo_Release` | `0x180ae4640` |  |
| 244 | `EOS_Ecom_QueryEntitlementToken` | `0x180e79300` |  |
| 245 | `EOS_Ecom_QueryEntitlements` | `0x180e79240` |  |
| 246 | `EOS_Ecom_QueryOffers` | `0x180e793c0` |  |
| 247 | `EOS_Ecom_QueryOwnership` | `0x180e78fe0` |  |
| 248 | `EOS_Ecom_QueryOwnershipBySandboxIds` | `0x180e790b0` |  |
| 249 | `EOS_Ecom_QueryOwnershipToken` | `0x180e79180` |  |
| 250 | `EOS_Ecom_RedeemEntitlements` | `0x180e79560` |  |
| 251 | `EOS_Ecom_Transaction_CopyEntitlementByIndex` | `0x180e7a190` |  |
| 252 | `EOS_Ecom_Transaction_GetEntitlementsCount` | `0x180e7a120` |  |
| 253 | `EOS_Ecom_Transaction_GetTransactionId` | `0x180e7a0b0` |  |
| 254 | `EOS_Ecom_Transaction_Release` | `0x180b7ce90` |  |
| 255 | `EOS_EndScopeEvent` | `0x180bf2ae0` |  |
| 256 | `EOS_EpicAccountId_FromString` | `0x18162c8f0` |  |
| 257 | `EOS_EpicAccountId_IsValid` | `0x18162c7d0` |  |
| 258 | `EOS_EpicAccountId_ToString` | `0x18162c7f0` |  |
| 259 | `EOS_EpicConnect_AddNotifyConnectionStatusChanged` | `0x180e7a200` |  |
| 260 | `EOS_EpicConnect_AddNotifyMessageReceived` | `0x180e7a310` |  |
| 261 | `EOS_EpicConnect_AddNotifySubscriptionStateChanged` | `0x180e7a420` |  |
| 262 | `EOS_EpicConnect_GetConnectionId` | `0x180e7a530` |  |
| 263 | `EOS_EpicConnect_RemoveNotifyConnectionStatusChanged` | `0x180e7a2a0` |  |
| 264 | `EOS_EpicConnect_RemoveNotifyMessageReceived` | `0x180e7a3b0` |  |
| 265 | `EOS_EpicConnect_RemoveNotifySubscriptionStateChanged` | `0x180e7a4c0` |  |
| 266 | `EOS_FeatureOverride_AddNotifyFeatureStateUpdated` | `0x180e7a7e0` |  |
| 267 | `EOS_FeatureOverride_GetFeatureState` | `0x180e7a780` |  |
| 268 | `EOS_FeatureOverride_RemoveNotifyFeatureStateUpdated` | `0x180e7a870` |  |
| 269 | `EOS_Friends_AcceptInvite` | `0x180e7aa50` |  |
| 270 | `EOS_Friends_AddNotifyBlockedUsersUpdate` | `0x180e7aef0` |  |
| 271 | `EOS_Friends_AddNotifyFriendsUpdate` | `0x180e7ad20` |  |
| 272 | `EOS_Friends_GetBlockedUserAtIndex` | `0x180e7ae80` |  |
| 273 | `EOS_Friends_GetBlockedUsersCount` | `0x180e7ae10` |  |
| 274 | `EOS_Friends_GetFriendAtIndex` | `0x180e7ac40` |  |
| 275 | `EOS_Friends_GetFriendsCount` | `0x180e7abd0` |  |
| 276 | `EOS_Friends_GetStatus` | `0x180e7acb0` |  |
| 277 | `EOS_Friends_QueryFriends` | `0x180e7a8d0` |  |
| 278 | `EOS_Friends_RejectInvite` | `0x180e7ab10` |  |
| 279 | `EOS_Friends_RemoveNotifyBlockedUsersUpdate` | `0x180e7af80` |  |
| 280 | `EOS_Friends_RemoveNotifyFriendsUpdate` | `0x180e7adb0` |  |
| 281 | `EOS_Friends_SendInvite` | `0x180e7a990` |  |
| 282 | `EOS_GameClips_AddNotifyClipSavedInfoChanged` | `0x180e7b320` |  |
| 283 | `EOS_GameClips_AddNotifyLogCollectionRequested` | `0x180e7b230` |  |
| 284 | `EOS_GameClips_AddNotifyMetricPublished` | `0x180e7b8a0` |  |
| 285 | `EOS_GameClips_AddNotifyStatusChanged` | `0x180e7b050` |  |
| 286 | `EOS_GameClips_AddNotifyUserStatusChanged` | `0x180e7b140` |  |
| 287 | `EOS_GameClips_Create` | `0x180e7b4e0` |  |
| 288 | `EOS_GameClips_Disable` | `0x180e7b480` |  |
| 289 | `EOS_GameClips_Enable` | `0x180e7b410` |  |
| 290 | `EOS_GameClips_EnableCleanAudio` | `0x180e7b670` |  |
| 291 | `EOS_GameClips_HideVideoArea` | `0x180e7b750` |  |
| 292 | `EOS_GameClips_Initialize` | `0x180e7afe0` |  |
| 293 | `EOS_GameClips_RecordVideoFrame` | `0x180e7b5e0` |  |
| 294 | `EOS_GameClips_RemoveNotifyClipSavedInfoChanged` | `0x180e7b3b0` |  |
| 295 | `EOS_GameClips_RemoveNotifyLogCollectionRequested` | `0x180e7b2c0` |  |
| 296 | `EOS_GameClips_RemoveNotifyMetricPublished` | `0x180e7b930` |  |
| 297 | `EOS_GameClips_RemoveNotifyStatusChanged` | `0x180e7b0e0` |  |
| 298 | `EOS_GameClips_RemoveNotifyUserStatusChanged` | `0x180e7b1d0` |  |
| 299 | `EOS_GameClips_SendCleanAudio` | `0x180e7b6e0` |  |
| 300 | `EOS_GameClips_SetMeta` | `0x180e7b830` |  |
| 301 | `EOS_GameClips_SetSetting` | `0x180e7b570` |  |
| 302 | `EOS_GameClips_UnHideVideoArea` | `0x180e7b7c0` |  |
| 303 | `EOS_GetVersion` | `0x180bed4a0` |  |
| 304 | `EOS_Initialize` | `0x180be8840` |  |
| 305 | `EOS_IntegratedPlatformOptionsContainer_Add` | `0x180e7b990` |  |
| 306 | `EOS_IntegratedPlatformOptionsContainer_Release` | `0x180b7ce90` |  |
| 307 | `EOS_IntegratedPlatform_AddNotifyUserLoginStatusChanged` | `0x180e7ba70` |  |
| 308 | `EOS_IntegratedPlatform_ClearUserPreLogoutCallback` | `0x180e7bbd0` |  |
| 309 | `EOS_IntegratedPlatform_CreateIntegratedPlatformOptionsContainer` | `0x180ec23a0` |  |
| 310 | `EOS_IntegratedPlatform_FinalizeDeferredUserLogout` | `0x180e7bc30` |  |
| 311 | `EOS_IntegratedPlatform_RemoveNotifyUserLoginStatusChanged` | `0x180e7bb00` |  |
| 312 | `EOS_IntegratedPlatform_SetUserLoginStatus` | `0x180e7ba00` |  |
| 313 | `EOS_IntegratedPlatform_SetUserPreLogoutCallback` | `0x180e7bb60` |  |
| 314 | `EOS_InventoryItem_CompareValueAsBool` | `0x180e7c790` |  |
| 315 | `EOS_InventoryItem_CompareValueAsDouble` | `0x180e7c870` |  |
| 316 | `EOS_InventoryItem_CompareValueAsDoubleSet` | `0x180e7c9c0` |  |
| 317 | `EOS_InventoryItem_CompareValueAsInt64` | `0x180e7c800` |  |
| 318 | `EOS_InventoryItem_CompareValueAsInt64Set` | `0x180e7c950` |  |
| 319 | `EOS_InventoryItem_CompareValueAsJson` | `0x180e7c720` |  |
| 320 | `EOS_InventoryItem_CompareValueAsString` | `0x180e7c6b0` |  |
| 321 | `EOS_InventoryItem_CompareValueAsStringSet` | `0x180e7ca30` |  |
| 322 | `EOS_InventoryItem_CompareValueAsTimestamp` | `0x180e7c8e0` |  |
| 323 | `EOS_InventoryItem_CopyHandle` | `0x180e7cdc0` |  |
| 324 | `EOS_InventoryItem_CreateSubItem` | `0x180e7caa0` |  |
| 325 | `EOS_InventoryItem_CreateSubItemFromPath` | `0x180e7cb10` |  |
| 326 | `EOS_InventoryItem_DeleteSubItem` | `0x180e7ccd0` |  |
| 327 | `EOS_InventoryItem_GetDoubleSetValueByIndex` | `0x180e7c100` |  |
| 328 | `EOS_InventoryItem_GetFullPath` | `0x180e7cd40` |  |
| 329 | `EOS_InventoryItem_GetInt64SetValueByIndex` | `0x180e7c090` |  |
| 330 | `EOS_InventoryItem_GetKey` | `0x180e7bca0` |  |
| 331 | `EOS_InventoryItem_GetStringSetValueByIndex` | `0x180e7c170` |  |
| 332 | `EOS_InventoryItem_GetSubItem` | `0x180e7cb80` |  |
| 333 | `EOS_InventoryItem_GetSubItemByIndex` | `0x180e7cbf0` |  |
| 334 | `EOS_InventoryItem_GetSubItemsCount` | `0x180e7cc60` |  |
| 335 | `EOS_InventoryItem_GetValueAsBool` | `0x180e7bed0` |  |
| 336 | `EOS_InventoryItem_GetValueAsDouble` | `0x180e7bfb0` |  |
| 337 | `EOS_InventoryItem_GetValueAsInt64` | `0x180e7bf40` |  |
| 338 | `EOS_InventoryItem_GetValueAsJsonString` | `0x180e7be60` |  |
| 339 | `EOS_InventoryItem_GetValueAsString` | `0x180e7bdf0` |  |
| 340 | `EOS_InventoryItem_GetValueAsTimestamp` | `0x180e7c020` |  |
| 341 | `EOS_InventoryItem_GetValueCount` | `0x180e7c1e0` |  |
| 342 | `EOS_InventoryItem_GetValueType` | `0x180e7bd80` |  |
| 343 | `EOS_InventoryItem_SetKey` | `0x180e7bd10` |  |
| 344 | `EOS_InventoryItem_SetValueAsBool` | `0x180e7c330` |  |
| 345 | `EOS_InventoryItem_SetValueAsDouble` | `0x180e7c410` |  |
| 346 | `EOS_InventoryItem_SetValueAsDoubleSet` | `0x180e7c560` |  |
| 347 | `EOS_InventoryItem_SetValueAsInt64` | `0x180e7c3a0` |  |
| 348 | `EOS_InventoryItem_SetValueAsInt64Set` | `0x180e7c4f0` |  |
| 349 | `EOS_InventoryItem_SetValueAsJson` | `0x180e7c2c0` |  |
| 350 | `EOS_InventoryItem_SetValueAsString` | `0x180e7c250` |  |
| 351 | `EOS_InventoryItem_SetValueAsStringSet` | `0x180e7c5d0` |  |
| 352 | `EOS_InventoryItem_SetValueAsTimestamp` | `0x180e7c480` |  |
| 353 | `EOS_InventoryItem_SetValueAsUndefined` | `0x180e7c640` |  |
| 354 | `EOS_Inventory_Close` | `0x180e91280` |  |
| 355 | `EOS_Inventory_CopyVersionByIndex` | `0x180e91490` |  |
| 356 | `EOS_Inventory_GetVersionsCount` | `0x180e91420` |  |
| 357 | `EOS_Inventory_Open` | `0x180e911b0` |  |
| 358 | `EOS_Inventory_QueryVersions` | `0x180e91350` |  |
| 359 | `EOS_Inventory_SetAdditionalSessionAuth` | `0x180e91680` |  |
| 360 | `EOS_Inventory_SetAdditionalSessionUserAuth` | `0x180e916f0` |  |
| 361 | `EOS_Inventory_Write` | `0x180e91500` |  |
| 362 | `EOS_Inventory_WriteTransaction` | `0x180e915c0` |  |
| 363 | `EOS_K3S_AddNotifyAdditionalPlaytimeGranted` | `0x180e7d730` |  |
| 364 | `EOS_K3S_AddNotifyEffectiveValueScheduleChanged` | `0x180e7d640` |  |
| 365 | `EOS_K3S_AddNotifyPlaytimeChanged` | `0x180e7dbc0` |  |
| 366 | `EOS_K3S_AddNotifyRemainingPlaytimeLimitReached` | `0x180e7d820` |  |
| 367 | `EOS_K3S_AddNotifySettingChanged` | `0x180e7d550` |  |
| 368 | `EOS_K3S_CopyPlaytimeScheduleWindow` | `0x180e7d4e0` |  |
| 369 | `EOS_K3S_CopySettingByIndex` | `0x180e7cf60` |  |
| 370 | `EOS_K3S_CopySettingByName` | `0x180e7cfd0` |  |
| 371 | `EOS_K3S_CreatePin` | `0x180e7d9d0` |  |
| 372 | `EOS_K3S_GetPlaytime` | `0x180e7d470` |  |
| 373 | `EOS_K3S_GetSettingCount` | `0x180e7cef0` |  |
| 374 | `EOS_K3S_GrantAdditionalPlaytime` | `0x180e7d3b0` |  |
| 375 | `EOS_K3S_PlaytimeScheduleWindow_Release` | `0x180ae4640` |  |
| 376 | `EOS_K3S_QuerySettings` | `0x180e7ce30` |  |
| 377 | `EOS_K3S_QueryUserInfo` | `0x180e7d100` |  |
| 378 | `EOS_K3S_RemoveNotifyAdditionalPlaytimeGranted` | `0x180e7d7c0` |  |
| 379 | `EOS_K3S_RemoveNotifyEffectiveValueScheduleChanged` | `0x180e7d6d0` |  |
| 380 | `EOS_K3S_RemoveNotifyPlaytimeChanged` | `0x180e7dc50` |  |
| 381 | `EOS_K3S_RemoveNotifyRemainingPlaytimeLimitReached` | `0x180e7d8b0` |  |
| 382 | `EOS_K3S_RemoveNotifySettingChanged` | `0x180e7d5e0` |  |
| 383 | `EOS_K3S_RequestAdditionalPlaytime` | `0x180e7d2f0` |  |
| 384 | `EOS_K3S_RequestConsent` | `0x180e7d910` |  |
| 385 | `EOS_K3S_SetCurrentPlaytimeActivity` | `0x180e7d280` |  |
| 386 | `EOS_K3S_SetRemainingPlaytimeLimits` | `0x180e7db50` |  |
| 387 | `EOS_K3S_Setting_Release` | `0x180f7bf20` |  |
| 388 | `EOS_K3S_UpdateSettings` | `0x180e7d040` |  |
| 389 | `EOS_K3S_UpdateUserInfo` | `0x180e7d1c0` |  |
| 390 | `EOS_K3S_VerifyPin` | `0x180e7da90` |  |
| 391 | `EOS_KWS_AddNotifyPermissionsUpdateReceived` | `0x180e7e1f0` |  |
| 392 | `EOS_KWS_CopyPermissionByIndex` | `0x180e7e110` |  |
| 393 | `EOS_KWS_CreateUser` | `0x180e7dd70` |  |
| 394 | `EOS_KWS_GetPermissionByKey` | `0x180e7e180` |  |
| 395 | `EOS_KWS_GetPermissionsCount` | `0x180e7e0a0` |  |
| 396 | `EOS_KWS_PermissionStatus_Release` | `0x180f58c60` |  |
| 397 | `EOS_KWS_QueryAgeGate` | `0x180e7dcb0` |  |
| 398 | `EOS_KWS_QueryPermissions` | `0x180e7de40` |  |
| 399 | `EOS_KWS_RemoveNotifyPermissionsUpdateReceived` | `0x180e7e280` |  |
| 400 | `EOS_KWS_RequestPermissions` | `0x180e7dfe0` |  |
| 401 | `EOS_KWS_UpdateParentEmail` | `0x180e7df20` |  |
| 402 | `EOS_Leaderboards_CopyLeaderboardDefinitionByIndex` | `0x180e7e410` |  |
| 403 | `EOS_Leaderboards_CopyLeaderboardDefinitionByLeaderboardId` | `0x180e7e480` |  |
| 404 | `EOS_Leaderboards_CopyLeaderboardRecordByIndex` | `0x180e7e620` |  |
| 405 | `EOS_Leaderboards_CopyLeaderboardRecordByUserId` | `0x180e7e690` |  |
| 406 | `EOS_Leaderboards_CopyLeaderboardUserScoreByIndex` | `0x180e7e830` |  |
| 407 | `EOS_Leaderboards_CopyLeaderboardUserScoreByUserId` | `0x180e7e8a0` |  |
| 408 | `EOS_Leaderboards_CreateLeaderboard` | `0x180e7e910` |  |
| 409 | `EOS_Leaderboards_Definition_Release` | `0x181003fe0` |  |
| 410 | `EOS_Leaderboards_GetLeaderboardDefinitionCount` | `0x180e7e3a0` |  |
| 411 | `EOS_Leaderboards_GetLeaderboardRecordCount` | `0x180e7e5b0` |  |
| 412 | `EOS_Leaderboards_GetLeaderboardUserScoreCount` | `0x180e7e7c0` |  |
| 413 | `EOS_Leaderboards_LeaderboardDefinition_Release` | `0x1810040e0` |  |
| 414 | `EOS_Leaderboards_LeaderboardRecord_Release` | `0x181004050` |  |
| 415 | `EOS_Leaderboards_LeaderboardUserScore_Release` | `0x180be8660` |  |
| 416 | `EOS_Leaderboards_QueryLeaderboardDefinitions` | `0x180e7e2e0` |  |
| 417 | `EOS_Leaderboards_QueryLeaderboardRanks` | `0x180e7e4f0` |  |
| 418 | `EOS_Leaderboards_QueryLeaderboardUserScores` | `0x180e7e700` |  |
| 419 | `EOS_Leaderboards_RemoveUser` | `0x180e7e9d0` |  |
| 420 | `EOS_Leaderboards_Reset` | `0x180e7ea90` |  |
| 421 | `EOS_LobbyDetails_CopyAttributeByIndex` | `0x180e80950` |  |
| 422 | `EOS_LobbyDetails_CopyAttributeByKey` | `0x180e809c0` |  |
| 423 | `EOS_LobbyDetails_CopyInfo` | `0x180e80800` |  |
| 424 | `EOS_LobbyDetails_CopyMemberAttributeByIndex` | `0x180e80b80` |  |
| 425 | `EOS_LobbyDetails_CopyMemberAttributeByKey` | `0x180e80bf0` |  |
| 426 | `EOS_LobbyDetails_CopyMemberInfo` | `0x180e80870` |  |
| 427 | `EOS_LobbyDetails_GetAttributeCount` | `0x180e808e0` |  |
| 428 | `EOS_LobbyDetails_GetLobbyOwner` | `0x180e80790` |  |
| 429 | `EOS_LobbyDetails_GetMemberAttributeCount` | `0x180e80b10` |  |
| 430 | `EOS_LobbyDetails_GetMemberByIndex` | `0x180e80aa0` |  |
| 431 | `EOS_LobbyDetails_GetMemberCount` | `0x180e80a30` |  |
| 432 | `EOS_LobbyDetails_Info_Release` | `0x181089c20` |  |
| 433 | `EOS_LobbyDetails_MemberInfo_Release` | `0x181089ca0` |  |
| 434 | `EOS_LobbyDetails_Release` | `0x1810412e0` |  |
| 435 | `EOS_LobbyModification_AddAttribute` | `0x180e80560` |  |
| 436 | `EOS_LobbyModification_AddMemberAttribute` | `0x180e80640` |  |
| 437 | `EOS_LobbyModification_Release` | `0x1810412e0` |  |
| 438 | `EOS_LobbyModification_RemoveAttribute` | `0x180e805d0` |  |
| 439 | `EOS_LobbyModification_RemoveMemberAttribute` | `0x180e806b0` |  |
| 440 | `EOS_LobbyModification_SetAllowedPlatformIds` | `0x180e80720` |  |
| 441 | `EOS_LobbyModification_SetBucketId` | `0x180e803a0` |  |
| 442 | `EOS_LobbyModification_SetInvitesAllowed` | `0x180e804f0` |  |
| 443 | `EOS_LobbyModification_SetMaxMembers` | `0x180e80480` |  |
| 444 | `EOS_LobbyModification_SetPermissionLevel` | `0x180e80410` |  |
| 445 | `EOS_LobbySearch_CopySearchResultByIndex` | `0x180e80fc0` |  |
| 446 | `EOS_LobbySearch_Find` | `0x180e80c60` |  |
| 447 | `EOS_LobbySearch_GetSearchResultCount` | `0x180e80f50` |  |
| 448 | `EOS_LobbySearch_Release` | `0x181041360` |  |
| 449 | `EOS_LobbySearch_RemoveParameter` | `0x180e80e70` |  |
| 450 | `EOS_LobbySearch_SetLobbyId` | `0x180e80d20` |  |
| 451 | `EOS_LobbySearch_SetMaxResults` | `0x180e80ee0` |  |
| 452 | `EOS_LobbySearch_SetParameter` | `0x180e80e00` |  |
| 453 | `EOS_LobbySearch_SetTargetUserId` | `0x180e80d90` |  |
| 454 | `EOS_Lobby_AddNotifyJoinLobbyAccepted` | `0x180e7fbc0` |  |
| 455 | `EOS_Lobby_AddNotifyLeaveLobbyRequested` | `0x180e802b0` |  |
| 456 | `EOS_Lobby_AddNotifyLobbyInviteAccepted` | `0x180e7f9e0` |  |
| 457 | `EOS_Lobby_AddNotifyLobbyInviteReceived` | `0x180e7f8f0` |  |
| 458 | `EOS_Lobby_AddNotifyLobbyInviteRejected` | `0x180e7fad0` |  |
| 459 | `EOS_Lobby_AddNotifyLobbyMemberStatusReceived` | `0x180e7f460` |  |
| 460 | `EOS_Lobby_AddNotifyLobbyMemberUpdateReceived` | `0x180e7f370` |  |
| 461 | `EOS_Lobby_AddNotifyLobbyUpdateReceived` | `0x180e7f280` |  |
| 462 | `EOS_Lobby_AddNotifyRTCRoomConnectionChanged` | `0x180e800c0` |  |
| 463 | `EOS_Lobby_AddNotifySendLobbyNativeInviteRequested` | `0x180e7fcb0` |  |
| 464 | `EOS_Lobby_Attribute_Release` | `0x181089b80` |  |
| 465 | `EOS_Lobby_CopyLobbyDetailsHandle` | `0x180e7fe80` |  |
| 466 | `EOS_Lobby_CopyLobbyDetailsHandleByInviteId` | `0x180e7fda0` |  |
| 467 | `EOS_Lobby_CopyLobbyDetailsHandleByUiEventId` | `0x180e7fe10` |  |
| 468 | `EOS_Lobby_CreateLobby` | `0x180e7eb50` |  |
| 469 | `EOS_Lobby_CreateLobbySearch` | `0x180e7f880` |  |
| 470 | `EOS_Lobby_DestroyLobby` | `0x180e7ec10` |  |
| 471 | `EOS_Lobby_GetConnectString` | `0x180e801b0` |  |
| 472 | `EOS_Lobby_GetInviteCount` | `0x180e7f790` |  |
| 473 | `EOS_Lobby_GetInviteIdByIndex` | `0x180e7f800` |  |
| 474 | `EOS_Lobby_GetRTCRoomName` | `0x180e7fef0` |  |
| 475 | `EOS_Lobby_HardMuteMember` | `0x180e7f1c0` |  |
| 476 | `EOS_Lobby_IsRTCRoomConnected` | `0x180e80050` |  |
| 477 | `EOS_Lobby_JoinLobby` | `0x180e7ecd0` |  |
| 478 | `EOS_Lobby_JoinLobbyById` | `0x180e7ed90` |  |
| 479 | `EOS_Lobby_JoinRTCRoom` | `0x180e7ff70` |  |
| 480 | `EOS_Lobby_KickMember` | `0x180e7f100` |  |
| 481 | `EOS_Lobby_LeaveLobby` | `0x180e7ee50` |  |
| 482 | `EOS_Lobby_LeaveRTCRoom` | `0x180e7ffe0` |  |
| 483 | `EOS_Lobby_ParseConnectString` | `0x180e80230` |  |
| 484 | `EOS_Lobby_PromoteMember` | `0x180e7f040` |  |
| 485 | `EOS_Lobby_QueryInvites` | `0x180e7f6d0` |  |
| 486 | `EOS_Lobby_RejectInvite` | `0x180e7f610` |  |
| 487 | `EOS_Lobby_RemoveNotifyJoinLobbyAccepted` | `0x180e7fc50` |  |
| 488 | `EOS_Lobby_RemoveNotifyLeaveLobbyRequested` | `0x180e80340` |  |
| 489 | `EOS_Lobby_RemoveNotifyLobbyInviteAccepted` | `0x180e7fa70` |  |
| 490 | `EOS_Lobby_RemoveNotifyLobbyInviteReceived` | `0x180e7f980` |  |
| 491 | `EOS_Lobby_RemoveNotifyLobbyInviteRejected` | `0x180e7fb60` |  |
| 492 | `EOS_Lobby_RemoveNotifyLobbyMemberStatusReceived` | `0x180e7f4f0` |  |
| 493 | `EOS_Lobby_RemoveNotifyLobbyMemberUpdateReceived` | `0x180e7f400` |  |
| 494 | `EOS_Lobby_RemoveNotifyLobbyUpdateReceived` | `0x180e7f310` |  |
| 495 | `EOS_Lobby_RemoveNotifyRTCRoomConnectionChanged` | `0x180e80150` |  |
| 496 | `EOS_Lobby_RemoveNotifySendLobbyNativeInviteRequested` | `0x180e7fd40` |  |
| 497 | `EOS_Lobby_SendInvite` | `0x180e7f550` |  |
| 498 | `EOS_Lobby_UpdateLobby` | `0x180e7ef80` |  |
| 499 | `EOS_Lobby_UpdateLobbyModification` | `0x180e7ef10` |  |
| 500 | `EOS_Logging_SetCallback` | `0x181132040` |  |
| 501 | `EOS_Logging_SetLogLevel` | `0x181132060` |  |
| 502 | `EOS_MatchmakingConstraint_AddCondition` | `0x180e824d0` |  |
| 503 | `EOS_MatchmakingConstraint_AddSubConstraint` | `0x180e82540` |  |
| 504 | `EOS_MatchmakingConstraint_Release` | `0x1810412e0` |  |
| 505 | `EOS_MatchmakingConstraint_Reset` | `0x180e825b0` |  |
| 506 | `EOS_Matchmaking_AddNotifyLobbyMemberJoined` | `0x180e82110` |  |
| 507 | `EOS_Matchmaking_AddNotifyLobbyMemberRemoved` | `0x180e82200` |  |
| 508 | `EOS_Matchmaking_AddNotifyLobbyStatusChanged` | `0x180e82020` |  |
| 509 | `EOS_Matchmaking_AddNotifySessionAssignmentRequestReceived` | `0x180e81490` |  |
| 510 | `EOS_Matchmaking_AddNotifySessionClosed` | `0x180e81580` |  |
| 511 | `EOS_Matchmaking_AddNotifySessionStateChanged` | `0x180e813a0` |  |
| 512 | `EOS_Matchmaking_AddNotifyTicketAssignmentReceived` | `0x180e822f0` |  |
| 513 | `EOS_Matchmaking_AddNotifyTicketClosed` | `0x180e823e0` |  |
| 514 | `EOS_Matchmaking_AddNotifyTicketQueueStatusChanged` | `0x180e81d50` |  |
| 515 | `EOS_Matchmaking_AddNotifyTicketStateChanged` | `0x180e81e40` |  |
| 516 | `EOS_Matchmaking_AddNotifyTicketStatusChanged` | `0x180e81f30` |  |
| 517 | `EOS_Matchmaking_CreateConstraint` | `0x180e81030` |  |
| 518 | `EOS_Matchmaking_CreateLobby` | `0x180e818b0` |  |
| 519 | `EOS_Matchmaking_DeregisterSession` | `0x180e812e0` |  |
| 520 | `EOS_Matchmaking_KickLobbyMember` | `0x180e81980` |  |
| 521 | `EOS_Matchmaking_PlayerCloseTicket` | `0x180e817f0` |  |
| 522 | `EOS_Matchmaking_PlayerJoinTicket` | `0x180e81730` |  |
| 523 | `EOS_Matchmaking_PlayerTicketPauseQueue` | `0x180e81bd0` |  |
| 524 | `EOS_Matchmaking_PlayerTicketPopQueue` | `0x180e81b10` |  |
| 525 | `EOS_Matchmaking_PlayerTicketResumeQueue` | `0x180e81c90` |  |
| 526 | `EOS_Matchmaking_RegisterBackfillSession` | `0x180e81160` |  |
| 527 | `EOS_Matchmaking_RegisterSession` | `0x180e810a0` |  |
| 528 | `EOS_Matchmaking_RemoveNotifyLobbyMemberJoined` | `0x180e821a0` |  |
| 529 | `EOS_Matchmaking_RemoveNotifyLobbyMemberRemoved` | `0x180e82290` |  |
| 530 | `EOS_Matchmaking_RemoveNotifyLobbyStatusChanged` | `0x180e820b0` |  |
| 531 | `EOS_Matchmaking_RemoveNotifySessionAssignmentRequestReceived` | `0x180e81520` |  |
| 532 | `EOS_Matchmaking_RemoveNotifySessionClosed` | `0x180e81610` |  |
| 533 | `EOS_Matchmaking_RemoveNotifySessionStateChanged` | `0x180e81430` |  |
| 534 | `EOS_Matchmaking_RemoveNotifyTicketAssignmentReceived` | `0x180e82380` |  |
| 535 | `EOS_Matchmaking_RemoveNotifyTicketClosed` | `0x180e82470` |  |
| 536 | `EOS_Matchmaking_RemoveNotifyTicketQueueStatusChanged` | `0x180e81de0` |  |
| 537 | `EOS_Matchmaking_RemoveNotifyTicketStateChanged` | `0x180e81ed0` |  |
| 538 | `EOS_Matchmaking_RemoveNotifyTicketStatusChanged` | `0x180e81fc0` |  |
| 539 | `EOS_Matchmaking_SendSessionAssignmentResponse` | `0x180e81670` |  |
| 540 | `EOS_Matchmaking_StartLobby` | `0x180e81a50` |  |
| 541 | `EOS_Matchmaking_UpdateBackfillSession` | `0x180e81220` |  |
| 542 | `EOS_Mercury_Initialize` | `0x1818c6190` |  |
| 543 | `EOS_Mercury_Shutdown` | `0x1818c6620` |  |
| 544 | `EOS_Mercury_Tick` | `0x1818c6790` |  |
| 545 | `EOS_Metrics_BeginPlayerSession` | `0x180e82620` |  |
| 546 | `EOS_Metrics_EndPlayerSession` | `0x180e82690` |  |
| 547 | `EOS_Moderation_GenerateKeys` | `0x180e82700` |  |
| 548 | `EOS_Mods_CopyModInfo` | `0x180e82a40` |  |
| 549 | `EOS_Mods_EnumerateMods` | `0x180e82970` |  |
| 550 | `EOS_Mods_InstallMod` | `0x180e827d0` |  |
| 551 | `EOS_Mods_ModInfo_Release` | `0x18113ecd0` |  |
| 552 | `EOS_Mods_UninstallMod` | `0x180e828a0` |  |
| 553 | `EOS_Mods_UpdateMod` | `0x180e82ab0` |  |
| 554 | `EOS_PartiesInternal_AddNotifyInviteCreated` | `0x180e8eda0` |  |
| 555 | `EOS_PartiesInternal_AddNotifyInviteExpired` | `0x180e8ee90` |  |
| 556 | `EOS_PartiesInternal_AddNotifyJoinRequestCreated` | `0x180e8f070` |  |
| 557 | `EOS_PartiesInternal_AddNotifyJoinRequestExpired` | `0x180e8f160` |  |
| 558 | `EOS_PartiesInternal_AddNotifyMemberConnected` | `0x180e8ead0` |  |
| 559 | `EOS_PartiesInternal_AddNotifyMemberDisconnected` | `0x180e8ebc0` |  |
| 560 | `EOS_PartiesInternal_AddNotifyMemberExpiredAfterDisconnect` | `0x180e8e800` |  |
| 561 | `EOS_PartiesInternal_AddNotifyMemberExpiredInSoloParty` | `0x180e8e9e0` |  |
| 562 | `EOS_PartiesInternal_AddNotifyMemberExpiredPartyDisbanded` | `0x180e8e8f0` |  |
| 563 | `EOS_PartiesInternal_AddNotifyMemberJoined` | `0x180e8e530` |  |
| 564 | `EOS_PartiesInternal_AddNotifyMemberKicked` | `0x180e8e710` |  |
| 565 | `EOS_PartiesInternal_AddNotifyMemberLeft` | `0x180e8e620` |  |
| 566 | `EOS_PartiesInternal_AddNotifyMemberStateUpdated` | `0x180e8ecb0` |  |
| 567 | `EOS_PartiesInternal_AddNotifyPartyUpdated` | `0x180e8ef80` |  |
| 568 | `EOS_PartiesInternal_AddNotifyRTCRoomConnectionChanged` | `0x180e8f250` |  |
| 569 | `EOS_PartiesInternal_AddNotifyRTCSOParticipantAudioStateChanged` | `0x180e8f430` |  |
| 570 | `EOS_PartiesInternal_AddNotifyRTCSORoomConnectionChanged` | `0x180e8f340` |  |
| 571 | `EOS_PartiesInternal_ClearMemberStateCache` | `0x180e8deb0` |  |
| 572 | `EOS_PartiesInternal_ClearPartyInfoByPartyIdCache` | `0x180e8df20` |  |
| 573 | `EOS_PartiesInternal_ClearPartyInfoCache` | `0x180e8df90` |  |
| 574 | `EOS_PartiesInternal_CopyMemberStateByPartyId` | `0x180e8de40` |  |
| 575 | `EOS_PartiesInternal_CopyPartyInfoByPartyId` | `0x180e8ddd0` |  |
| 576 | `EOS_PartiesInternal_CopyPartyInfoByUserId` | `0x180e8dd60` |  |
| 577 | `EOS_PartiesInternal_CreateParty` | `0x180e8d2c0` |  |
| 578 | `EOS_PartiesInternal_DeclineAllInvites` | `0x180e8d810` |  |
| 579 | `EOS_PartiesInternal_DeclineGroupInvite` | `0x180e8d750` |  |
| 580 | `EOS_PartiesInternal_DeclineInvite` | `0x180e8d690` |  |
| 581 | `EOS_PartiesInternal_DeclineJoinRequest` | `0x180e8d990` |  |
| 582 | `EOS_PartiesInternal_DisconnectFromParty` | `0x180e8db10` |  |
| 583 | `EOS_PartiesInternal_GetParty` | `0x180e8d510` |  |
| 584 | `EOS_PartiesInternal_GetRTCRoomName` | `0x180e8e000` |  |
| 585 | `EOS_PartiesInternal_JoinPartyByGroup` | `0x180e8dbd0` |  |
| 586 | `EOS_PartiesInternal_JoinPartyByPartyId` | `0x180e8d390` |  |
| 587 | `EOS_PartiesInternal_JoinRTCRoom` | `0x180e8e080` |  |
| 588 | `EOS_PartiesInternal_KeepMemberAlive` | `0x180e8e3a0` |  |
| 589 | `EOS_PartiesInternal_KickMember` | `0x180e8e460` |  |
| 590 | `EOS_PartiesInternal_LeaveParty` | `0x180e8da50` |  |
| 591 | `EOS_PartiesInternal_LeaveRTCRoom` | `0x180e8e150` |  |
| 592 | `EOS_PartiesInternal_PartyInfo_Release` | `0x1811ad900` |  |
| 593 | `EOS_PartiesInternal_PartyMemberInfo_Release` | `0x1811ad8d0` |  |
| 594 | `EOS_PartiesInternal_PromoteMember` | `0x180e8e2d0` |  |
| 595 | `EOS_PartiesInternal_QueryUserPartyInfo` | `0x180e8dca0` |  |
| 596 | `EOS_PartiesInternal_RemoveNotifyInviteCreated` | `0x180e8ee30` |  |
| 597 | `EOS_PartiesInternal_RemoveNotifyInviteExpired` | `0x180e8ef20` |  |
| 598 | `EOS_PartiesInternal_RemoveNotifyJoinRequestCreated` | `0x180e8f100` |  |
| 599 | `EOS_PartiesInternal_RemoveNotifyJoinRequestExpired` | `0x180e8f1f0` |  |
| 600 | `EOS_PartiesInternal_RemoveNotifyMemberConnected` | `0x180e8eb60` |  |
| 601 | `EOS_PartiesInternal_RemoveNotifyMemberDisconnected` | `0x180e8ec50` |  |
| 602 | `EOS_PartiesInternal_RemoveNotifyMemberExpiredAfterDisconnect` | `0x180e8e890` |  |
| 603 | `EOS_PartiesInternal_RemoveNotifyMemberExpiredInSoloParty` | `0x180e8ea70` |  |
| 604 | `EOS_PartiesInternal_RemoveNotifyMemberExpiredPartyDisbanded` | `0x180e8e980` |  |
| 605 | `EOS_PartiesInternal_RemoveNotifyMemberJoined` | `0x180e8e5c0` |  |
| 606 | `EOS_PartiesInternal_RemoveNotifyMemberKicked` | `0x180e8e7a0` |  |
| 607 | `EOS_PartiesInternal_RemoveNotifyMemberLeft` | `0x180e8e6b0` |  |
| 608 | `EOS_PartiesInternal_RemoveNotifyMemberStateUpdated` | `0x180e8ed40` |  |
| 609 | `EOS_PartiesInternal_RemoveNotifyPartyUpdated` | `0x180e8f010` |  |
| 610 | `EOS_PartiesInternal_RemoveNotifyRTCRoomConnectionChanged` | `0x180e8f2e0` |  |
| 611 | `EOS_PartiesInternal_RemoveNotifyRTCSOParticipantAudioStateChanged` | `0x180e8f4c0` |  |
| 612 | `EOS_PartiesInternal_RemoveNotifyRTCSORoomConnectionChanged` | `0x180e8f3d0` |  |
| 613 | `EOS_PartiesInternal_SendInvite` | `0x180e8d5d0` |  |
| 614 | `EOS_PartiesInternal_SendJoinRequest` | `0x180e8d8d0` |  |
| 615 | `EOS_PartiesInternal_UpdateMemberState` | `0x180e8e210` |  |
| 616 | `EOS_PartiesInternal_UpdateParty` | `0x180e8d450` |  |
| 617 | `EOS_Parties_AddNotifyMemberJoined` | `0x180e82bf0` |  |
| 618 | `EOS_Parties_AddNotifyMemberLeft` | `0x180e82ce0` |  |
| 619 | `EOS_Parties_AddNotifyUserPartyInfoCached` | `0x180e82ec0` |  |
| 620 | `EOS_Parties_AddNotifyUserRefreshPartyInfo` | `0x180e82dd0` |  |
| 621 | `EOS_Parties_CopyUserPartyInfoByUserId` | `0x180e82b80` |  |
| 622 | `EOS_Parties_RemoveNotifyMemberJoined` | `0x180e82c80` |  |
| 623 | `EOS_Parties_RemoveNotifyMemberLeft` | `0x180e82d70` |  |
| 624 | `EOS_Parties_RemoveNotifyUserPartyInfoCached` | `0x180e82f50` |  |
| 625 | `EOS_Parties_RemoveNotifyUserRefreshPartyInfo` | `0x180e82e60` |  |
| 626 | `EOS_Parties_SetSyncMode` | `0x180e83070` |  |
| 627 | `EOS_Parties_UserPartyInfo_Release` | `0x181175fa0` |  |
| 628 | `EOS_Parties_YieldLeadership` | `0x180e82fb0` |  |
| 629 | `EOS_Platform_CheckForLauncherAndRestart` | `0x180e90800` |  |
| 630 | `EOS_Platform_Create` | `0x180beb610` |  |
| 631 | `EOS_Platform_GetAchievementsInterface` | `0x180e8fac0` |  |
| 632 | `EOS_Platform_GetActiveCountryCode` | `0x180e90540` |  |
| 633 | `EOS_Platform_GetActiveLocaleCode` | `0x180e905c0` |  |
| 634 | `EOS_Platform_GetAntiCheatClientInterface` | `0x180e8fc40` |  |
| 635 | `EOS_Platform_GetAntiCheatServerInterface` | `0x180e8fca0` |  |
| 636 | `EOS_Platform_GetApplicationStatus` | `0x180e90950` |  |
| 637 | `EOS_Platform_GetAuthInterface` | `0x180e8f5e0` |  |
| 638 | `EOS_Platform_GetConnectInterface` | `0x180e8f640` |  |
| 639 | `EOS_Platform_GetCustomInvitesInterface` | `0x180e90120` |  |
| 640 | `EOS_Platform_GetDesktopCrossplayStatus` | `0x180e90870` |  |
| 641 | `EOS_Platform_GetEULATrackingInterface` | `0x180e90360` |  |
| 642 | `EOS_Platform_GetEcomInterface` | `0x180e8f6a0` |  |
| 643 | `EOS_Platform_GetEpicConnectInterface` | `0x180e903c0` |  |
| 644 | `EOS_Platform_GetFeatureOverrideInterface` | `0x180e902a0` |  |
| 645 | `EOS_Platform_GetFriendsInterface` | `0x180e8f760` |  |
| 646 | `EOS_Platform_GetGameClipsInterface` | `0x180e90180` |  |
| 647 | `EOS_Platform_GetIntegratedPlatformInterface` | `0x180e901e0` |  |
| 648 | `EOS_Platform_GetInventoryInterface` | `0x180e90060` |  |
| 649 | `EOS_Platform_GetK3SInterface` | `0x180e8ff40` |  |
| 650 | `EOS_Platform_GetKWSInterface` | `0x180e8fee0` |  |
| 651 | `EOS_Platform_GetLeaderboardsInterface` | `0x180e8fb80` |  |
| 652 | `EOS_Platform_GetLobbyInterface` | `0x180e8f880` |  |
| 653 | `EOS_Platform_GetMatchmakingInterface` | `0x180e90300` |  |
| 654 | `EOS_Platform_GetMetricsInterface` | `0x180e8f580` |  |
| 655 | `EOS_Platform_GetModerationInterface` | `0x180e90240` |  |
| 656 | `EOS_Platform_GetModsInterface` | `0x180e8fbe0` |  |
| 657 | `EOS_Platform_GetNetworkStatus` | `0x180e90a20` |  |
| 658 | `EOS_Platform_GetOverrideCountryCode` | `0x180e90640` |  |
| 659 | `EOS_Platform_GetOverrideLocaleCode` | `0x180e906b0` |  |
| 660 | `EOS_Platform_GetPartiesInterface` | `0x180e90420` |  |
| 661 | `EOS_Platform_GetPartiesInternalInterface` | `0x180e90480` |  |
| 662 | `EOS_Platform_GetPlayerDataStorageInterface` | `0x180e8fa00` |  |
| 663 | `EOS_Platform_GetPlayerLeaseInterface` | `0x180e904e0` |  |
| 664 | `EOS_Platform_GetPresenceInterface` | `0x180e8f7c0` |  |
| 665 | `EOS_Platform_GetProgressionSnapshotInterface` | `0x180e8fdc0` |  |
| 666 | `EOS_Platform_GetRTCAdminInterface` | `0x180e8f9a0` |  |
| 667 | `EOS_Platform_GetRTCInterface` | `0x180e8f940` |  |
| 668 | `EOS_Platform_GetReportsInterface` | `0x180e8fe20` |  |
| 669 | `EOS_Platform_GetSanctionsInterface` | `0x180e8fe80` |  |
| 670 | `EOS_Platform_GetSessionsInterface` | `0x180e8f820` |  |
| 671 | `EOS_Platform_GetStatsInterface` | `0x180e8fb20` |  |
| 672 | `EOS_Platform_GetTextChatClientInterface` | `0x180e8fd00` |  |
| 673 | `EOS_Platform_GetTextChatServerInterface` | `0x180e8fd60` |  |
| 674 | `EOS_Platform_GetTextToSpeechInterface` | `0x180e8ffa0` |  |
| 675 | `EOS_Platform_GetTitleStorageInterface` | `0x180e8fa60` |  |
| 676 | `EOS_Platform_GetUIInterface` | `0x180e8f700` |  |
| 677 | `EOS_Platform_GetUserInfoInterface` | `0x180e8f8e0` |  |
| 678 | `EOS_Platform_GetWeblinksInterface` | `0x180e90000` |  |
| 679 | `EOS_Platform_GetWorldInventoryInterface` | `0x180e900c0` |  |
| 680 | `EOS_Platform_Release` | `0x180beb940` |  |
| 681 | `EOS_Platform_SetApplicationStatus` | `0x180e908e0` |  |
| 682 | `EOS_Platform_SetNetworkStatus` | `0x180e909b0` |  |
| 683 | `EOS_Platform_SetOverrideCountryCode` | `0x180e90720` |  |
| 684 | `EOS_Platform_SetOverrideLocaleCode` | `0x180e90790` |  |
| 685 | `EOS_Platform_Tick` | `0x180e8f520` |  |
| 686 | `EOS_PlayerDataStorageFileTransferRequest_CancelRequest` | `0x180e91150` |  |
| 687 | `EOS_PlayerDataStorageFileTransferRequest_GetFileRequestState` | `0x180e91080` |  |
| 688 | `EOS_PlayerDataStorageFileTransferRequest_GetFilename` | `0x180e910e0` |  |
| 689 | `EOS_PlayerDataStorageFileTransferRequest_Release` | `0x1810412e0` |  |
| 690 | `EOS_PlayerDataStorage_CopyFileMetadataAtIndex` | `0x180e90ce0` |  |
| 691 | `EOS_PlayerDataStorage_CopyFileMetadataByFilename` | `0x180e90c00` |  |
| 692 | `EOS_PlayerDataStorage_DeleteCache` | `0x180e90ff0` |  |
| 693 | `EOS_PlayerDataStorage_DeleteFile` | `0x180e90e10` |  |
| 694 | `EOS_PlayerDataStorage_DuplicateFile` | `0x180e90d50` |  |
| 695 | `EOS_PlayerDataStorage_FileMetadata_Release` | `0x1812305f0` |  |
| 696 | `EOS_PlayerDataStorage_GetFileMetadataCount` | `0x180e90c70` |  |
| 697 | `EOS_PlayerDataStorage_QueryFile` | `0x180e90a80` |  |
| 698 | `EOS_PlayerDataStorage_QueryFileList` | `0x180e90b40` |  |
| 699 | `EOS_PlayerDataStorage_ReadFile` | `0x180e90ed0` |  |
| 700 | `EOS_PlayerDataStorage_WriteFile` | `0x180e90f60` |  |
| 701 | `EOS_PlayerLease_AddNotifyInitializationMismatch` | `0x180e919e0` |  |
| 702 | `EOS_PlayerLease_AddNotifyLeaseRevoked` | `0x180e918f0` |  |
| 703 | `EOS_PlayerLease_CopyLeaseToken` | `0x180e91ad0` |  |
| 704 | `EOS_PlayerLease_GetGracePeriodMinutes` | `0x180e917c0` |  |
| 705 | `EOS_PlayerLease_GetStatus` | `0x180e91760` |  |
| 706 | `EOS_PlayerLease_LeaseToken_Release` | `0x180a8ba30` |  |
| 707 | `EOS_PlayerLease_RemoveNotifyInitializationMismatch` | `0x180e91a70` |  |
| 708 | `EOS_PlayerLease_RemoveNotifyLeaseRevoked` | `0x180e91980` |  |
| 709 | `EOS_PlayerLease_SetRevocationBehavior` | `0x180e91830` |  |
| 710 | `EOS_PresenceModification_DeleteData` | `0x180e92750` |  |
| 711 | `EOS_PresenceModification_GlobalClearParty` | `0x180e928a0` |  |
| 712 | `EOS_PresenceModification_GlobalSetParty` | `0x180e92830` |  |
| 713 | `EOS_PresenceModification_GlobalSetStatusSettings` | `0x180e92910` |  |
| 714 | `EOS_PresenceModification_Release` | `0x180b7ce90` |  |
| 715 | `EOS_PresenceModification_SetData` | `0x180e926e0` |  |
| 716 | `EOS_PresenceModification_SetJoinInfo` | `0x180e927c0` |  |
| 717 | `EOS_PresenceModification_SetRawRichText` | `0x180e92670` |  |
| 718 | `EOS_PresenceModification_SetStatus` | `0x180e92520` |  |
| 719 | `EOS_PresenceModification_SetTemplateData` | `0x180e92600` |  |
| 720 | `EOS_PresenceModification_SetTemplateId` | `0x180e92590` |  |
| 721 | `EOS_Presence_AddNotifyJoinGameAccepted` | `0x180e91fe0` |  |
| 722 | `EOS_Presence_AddNotifyOnPresenceChanged` | `0x180e91ef0` |  |
| 723 | `EOS_Presence_CopyPresence` | `0x180e91d50` |  |
| 724 | `EOS_Presence_CreatePresenceModification` | `0x180e91dc0` |  |
| 725 | `EOS_Presence_GetInvisible` | `0x180e91ce0` |  |
| 726 | `EOS_Presence_GetJoinInfo` | `0x180e920d0` |  |
| 727 | `EOS_Presence_GlobalAddNotifyOnPresenceChanged` | `0x180e92430` |  |
| 728 | `EOS_Presence_GlobalCopyPresence` | `0x180e92350` |  |
| 729 | `EOS_Presence_GlobalCreatePresenceModification` | `0x180e92140` |  |
| 730 | `EOS_Presence_GlobalHasExplicitPresence` | `0x180e923c0` |  |
| 731 | `EOS_Presence_GlobalInfo_Release` | `0x181277bc0` |  |
| 732 | `EOS_Presence_GlobalQueryPresence` | `0x180e92280` |  |
| 733 | `EOS_Presence_GlobalRemoveNotifyOnPresenceChanged` | `0x180e924c0` |  |
| 734 | `EOS_Presence_HasExplicitPresence` | `0x180e91c70` |  |
| 735 | `EOS_Presence_HasPresence` | `0x180e91c00` |  |
| 736 | `EOS_Presence_Info_Release` | `0x181277a00` |  |
| 737 | `EOS_Presence_QueryPresence` | `0x180e91b40` |  |
| 738 | `EOS_Presence_RemoveNotifyJoinGameAccepted` | `0x180e92070` |  |
| 739 | `EOS_Presence_RemoveNotifyOnPresenceChanged` | `0x180e91f80` |  |
| 740 | `EOS_Presence_SetGlobalPresence` | `0x180e921b0` |  |
| 741 | `EOS_Presence_SetPresence` | `0x180e91e30` |  |
| 742 | `EOS_ProductUserId_FromString` | `0x18162d590` |  |
| 743 | `EOS_ProductUserId_IsValid` | `0x18162d470` |  |
| 744 | `EOS_ProductUserId_ToString` | `0x18162d490` |  |
| 745 | `EOS_ProgressionSnapshot_AddProgression` | `0x180e929f0` |  |
| 746 | `EOS_ProgressionSnapshot_BeginSnapshot` | `0x180e92980` |  |
| 747 | `EOS_ProgressionSnapshot_DeleteSnapshot` | `0x180e92b90` |  |
| 748 | `EOS_ProgressionSnapshot_EndSnapshot` | `0x180e92b20` |  |
| 749 | `EOS_ProgressionSnapshot_SubmitSnapshot` | `0x180e92a60` |  |
| 750 | `EOS_RTCAdmin_CopyUserTokenByIndex` | `0x180e936f0` |  |
| 751 | `EOS_RTCAdmin_CopyUserTokenByUserId` | `0x180e93760` |  |
| 752 | `EOS_RTCAdmin_Kick` | `0x180e937d0` |  |
| 753 | `EOS_RTCAdmin_QueryJoinRoomToken` | `0x180e93620` |  |
| 754 | `EOS_RTCAdmin_SetParticipantHardMute` | `0x180e93890` |  |
| 755 | `EOS_RTCAdmin_UserToken_Release` | `0x180a8ba30` |  |
| 756 | `EOS_RTCAudioModeration_AddNotifyParticipantStatusChanged` | `0x180e95710` |  |
| 757 | `EOS_RTCAudioModeration_AddNotifyRecordBound` | `0x180e95ab0` |  |
| 758 | `EOS_RTCAudioModeration_AddNotifyRecordCreated` | `0x180e958d0` |  |
| 759 | `EOS_RTCAudioModeration_AddNotifyRecordDestroyed` | `0x180e959c0` |  |
| 760 | `EOS_RTCAudioModeration_BindRoom` | `0x180e95800` |  |
| 761 | `EOS_RTCAudioModeration_CopyRecordInformation` | `0x180e956a0` |  |
| 762 | `EOS_RTCAudioModeration_Create` | `0x180e95060` |  |
| 763 | `EOS_RTCAudioModeration_CreateBuffer` | `0x180e94ee0` |  |
| 764 | `EOS_RTCAudioModeration_Destroy` | `0x180e952b0` |  |
| 765 | `EOS_RTCAudioModeration_DestroyBuffer` | `0x180e94fa0` |  |
| 766 | `EOS_RTCAudioModeration_QueryRecordInformation` | `0x180e955e0` |  |
| 767 | `EOS_RTCAudioModeration_RecordInformation_Release` | `0x181368210` |  |
| 768 | `EOS_RTCAudioModeration_RemoveNotifyParticipantStatusChanged` | `0x180e957a0` |  |
| 769 | `EOS_RTCAudioModeration_RemoveNotifyRecordBound` | `0x180e95b40` |  |
| 770 | `EOS_RTCAudioModeration_RemoveNotifyRecordCreated` | `0x180e95960` |  |
| 771 | `EOS_RTCAudioModeration_RemoveNotifyRecordDestroyed` | `0x180e95a50` |  |
| 772 | `EOS_RTCAudioModeration_Resume` | `0x180e95130` |  |
| 773 | `EOS_RTCAudioModeration_StartUpload` | `0x180e95370` |  |
| 774 | `EOS_RTCAudioModeration_StopUpload` | `0x180e95440` |  |
| 775 | `EOS_RTCAudioModeration_Suspend` | `0x180e951f0` |  |
| 776 | `EOS_RTCAudioModeration_UpdateSendingSignature` | `0x180e95500` |  |
| 777 | `EOS_RTCAudio_AddNotifyAudioBeforeRender` | `0x180e94430` |  |
| 778 | `EOS_RTCAudio_AddNotifyAudioBeforeSend` | `0x180e94340` |  |
| 779 | `EOS_RTCAudio_AddNotifyAudioDevicesChanged` | `0x180e94070` |  |
| 780 | `EOS_RTCAudio_AddNotifyAudioInputState` | `0x180e94160` |  |
| 781 | `EOS_RTCAudio_AddNotifyAudioOutputState` | `0x180e94250` |  |
| 782 | `EOS_RTCAudio_AddNotifyParticipantUpdated` | `0x180e93f80` |  |
| 783 | `EOS_RTCAudio_CopyInputDeviceInformationByIndex` | `0x180e947d0` |  |
| 784 | `EOS_RTCAudio_CopyOutputDeviceInformationByIndex` | `0x180e94970` |  |
| 785 | `EOS_RTCAudio_GetAudioInputDeviceByIndex` | `0x180e94cb0` |  |
| 786 | `EOS_RTCAudio_GetAudioInputDevicesCount` | `0x180e94c40` |  |
| 787 | `EOS_RTCAudio_GetAudioOutputDeviceByIndex` | `0x180e94d90` |  |
| 788 | `EOS_RTCAudio_GetAudioOutputDevicesCount` | `0x180e94d20` |  |
| 789 | `EOS_RTCAudio_GetInputDevicesCount` | `0x180e94760` |  |
| 790 | `EOS_RTCAudio_GetModerationInterface` | `0x180e93950` |  |
| 791 | `EOS_RTCAudio_GetOutputDevicesCount` | `0x180e94900` |  |
| 792 | `EOS_RTCAudio_InputDeviceInformation_Release` | `0x1812db350` |  |
| 793 | `EOS_RTCAudio_OutputDeviceInformation_Release` | `0x1812db3f0` |  |
| 794 | `EOS_RTCAudio_QueryInputDevicesInformation` | `0x180e946a0` |  |
| 795 | `EOS_RTCAudio_QueryOutputDevicesInformation` | `0x180e94840` |  |
| 796 | `EOS_RTCAudio_RegisterPlatformAudioUser` | `0x180e94b60` |  |
| 797 | `EOS_RTCAudio_RegisterPlatformUser` | `0x180e94520` |  |
| 798 | `EOS_RTCAudio_RemoveNotifyAudioBeforeRender` | `0x180e944c0` |  |
| 799 | `EOS_RTCAudio_RemoveNotifyAudioBeforeSend` | `0x180e943d0` |  |
| 800 | `EOS_RTCAudio_RemoveNotifyAudioDevicesChanged` | `0x180e94100` |  |
| 801 | `EOS_RTCAudio_RemoveNotifyAudioInputState` | `0x180e941f0` |  |
| 802 | `EOS_RTCAudio_RemoveNotifyAudioOutputState` | `0x180e942e0` |  |
| 803 | `EOS_RTCAudio_RemoveNotifyParticipantUpdated` | `0x180e94010` |  |
| 804 | `EOS_RTCAudio_SendAudio` | `0x180e939b0` |  |
| 805 | `EOS_RTCAudio_SetAudioInputSettings` | `0x180e94e00` |  |
| 806 | `EOS_RTCAudio_SetAudioOutputSettings` | `0x180e94e70` |  |
| 807 | `EOS_RTCAudio_SetInputDeviceSettings` | `0x180e949e0` |  |
| 808 | `EOS_RTCAudio_SetOutputDeviceSettings` | `0x180e94aa0` |  |
| 809 | `EOS_RTCAudio_SetPosition` | `0x180e93ea0` |  |
| 810 | `EOS_RTCAudio_SetPriorityList` | `0x180e93f10` |  |
| 811 | `EOS_RTCAudio_UnregisterPlatformAudioUser` | `0x180e94bd0` |  |
| 812 | `EOS_RTCAudio_UnregisterPlatformUser` | `0x180e945e0` |  |
| 813 | `EOS_RTCAudio_UpdateEchoReference` | `0x180e93a20` |  |
| 814 | `EOS_RTCAudio_UpdateParticipantVolume` | `0x180e93dd0` |  |
| 815 | `EOS_RTCAudio_UpdateReceiving` | `0x180e93b60` |  |
| 816 | `EOS_RTCAudio_UpdateReceivingVolume` | `0x180e93d00` |  |
| 817 | `EOS_RTCAudio_UpdateSending` | `0x180e93a90` |  |
| 818 | `EOS_RTCAudio_UpdateSendingVolume` | `0x180e93c30` |  |
| 819 | `EOS_RTCData_AddNotifyDataReceived` | `0x180e95ba0` |  |
| 820 | `EOS_RTCData_AddNotifyParticipantUpdated` | `0x180e95ea0` |  |
| 821 | `EOS_RTCData_RemoveNotifyDataReceived` | `0x180e95c30` |  |
| 822 | `EOS_RTCData_RemoveNotifyParticipantUpdated` | `0x180e95f30` |  |
| 823 | `EOS_RTCData_SendData` | `0x180e95c90` |  |
| 824 | `EOS_RTCData_UpdateReceiving` | `0x180e95dd0` |  |
| 825 | `EOS_RTCData_UpdateSending` | `0x180e95d00` |  |
| 826 | `EOS_RTCUserId_FromEpicAccountId` | `0x18129a4d0` |  |
| 827 | `EOS_RTCUserId_FromProductUserId` | `0x18129a5d0` |  |
| 828 | `EOS_RTCUserId_IsValid` | `0x18129a3b0` |  |
| 829 | `EOS_RTCUserId_ToEpicAccountId` | `0x18129a6c0` |  |
| 830 | `EOS_RTCUserId_ToProductUserId` | `0x18129a760` |  |
| 831 | `EOS_RTCUserId_ToString` | `0x18129a400` |  |
| 832 | `EOS_RTCVideo_AddNotifyParticipantUpdated` | `0x180e96080` |  |
| 833 | `EOS_RTCVideo_AddNotifyVideoReceived` | `0x180e95f90` |  |
| 834 | `EOS_RTCVideo_CreateOutgoingVideoFrameFormat` | `0x180e96170` |  |
| 835 | `EOS_RTCVideo_RemoveNotifyParticipantUpdated` | `0x180e96110` |  |
| 836 | `EOS_RTCVideo_RemoveNotifyVideoReceived` | `0x180e96020` |  |
| 837 | `EOS_RTCVideo_SendVideo` | `0x180e96330` |  |
| 838 | `EOS_RTCVideo_SetAdaptVideoFrameCallback` | `0x180e961e0` |  |
| 839 | `EOS_RTCVideo_SetVideoAllocationCallback` | `0x180e96250` |  |
| 840 | `EOS_RTCVideo_SetVideoReleaseCallback` | `0x180e962c0` |  |
| 841 | `EOS_RTCVideo_UpdateReceiving` | `0x180e96470` |  |
| 842 | `EOS_RTCVideo_UpdateSending` | `0x180e963a0` |  |
| 843 | `EOS_RTC_AddNotifyConnectionState` | `0x180e93180` |  |
| 844 | `EOS_RTC_AddNotifyDisconnected` | `0x180e93090` |  |
| 845 | `EOS_RTC_AddNotifyParticipantStatusChanged` | `0x180e93270` |  |
| 846 | `EOS_RTC_AddNotifyRoomBeforeJoin` | `0x180e93360` |  |
| 847 | `EOS_RTC_AddNotifyRoomStatisticsUpdated` | `0x180e93530` |  |
| 848 | `EOS_RTC_BlockParticipant` | `0x180e92fc0` |  |
| 849 | `EOS_RTC_GetAudioInterface` | `0x180e92d10` |  |
| 850 | `EOS_RTC_GetDataInterface` | `0x180e92dd0` |  |
| 851 | `EOS_RTC_GetVideoInterface` | `0x180e92d70` |  |
| 852 | `EOS_RTC_JoinRoom` | `0x180e92e30` |  |
| 853 | `EOS_RTC_LeaveRoom` | `0x180e92f00` |  |
| 854 | `EOS_RTC_RemoveNotifyConnectionState` | `0x180e93210` |  |
| 855 | `EOS_RTC_RemoveNotifyDisconnected` | `0x180e93120` |  |
| 856 | `EOS_RTC_RemoveNotifyParticipantStatusChanged` | `0x180e93300` |  |
| 857 | `EOS_RTC_RemoveNotifyRoomBeforeJoin` | `0x180e933f0` |  |
| 858 | `EOS_RTC_RemoveNotifyRoomStatisticsUpdated` | `0x180e935c0` |  |
| 859 | `EOS_RTC_SetRoomSetting` | `0x180e934c0` |  |
| 860 | `EOS_RTC_SetSetting` | `0x180e93450` |  |
| 861 | `EOS_Reports_SendPlayerBehaviorReport` | `0x180e92c50` |  |
| 862 | `EOS_Sanctions_CopyPlayerSanctionByIndex` | `0x180e96670` |  |
| 863 | `EOS_Sanctions_CreatePlayerSanctionAppeal` | `0x180e966e0` |  |
| 864 | `EOS_Sanctions_GetPlayerSanctionCount` | `0x180e96600` |  |
| 865 | `EOS_Sanctions_PlayerSanction_Release` | `0x180a8ba30` |  |
| 866 | `EOS_Sanctions_QueryActivePlayerSanctions` | `0x180e96540` |  |
| 867 | `EOS_SessionDetails_Attribute_Release` | `0x181089b80` |  |
| 868 | `EOS_SessionDetails_CopyInfo` | `0x180e97f70` |  |
| 869 | `EOS_SessionDetails_CopySessionAttributeByIndex` | `0x180e98050` |  |
| 870 | `EOS_SessionDetails_CopySessionAttributeByKey` | `0x180e980c0` |  |
| 871 | `EOS_SessionDetails_GetSessionAttributeCount` | `0x180e97fe0` |  |
| 872 | `EOS_SessionDetails_Info_Release` | `0x181417e40` |  |
| 873 | `EOS_SessionDetails_Release` | `0x1810412e0` |  |
| 874 | `EOS_SessionModification_AddAttribute` | `0x180e97d40` |  |
| 875 | `EOS_SessionModification_Release` | `0x1810412e0` |  |
| 876 | `EOS_SessionModification_RemoveAttribute` | `0x180e97db0` |  |
| 877 | `EOS_SessionModification_SetAllowedPlatformIds` | `0x180e97cd0` |  |
| 878 | `EOS_SessionModification_SetBucketId` | `0x180e97a30` |  |
| 879 | `EOS_SessionModification_SetHostAddress` | `0x180e97aa0` |  |
| 880 | `EOS_SessionModification_SetInvitesAllowed` | `0x180e97c60` |  |
| 881 | `EOS_SessionModification_SetJoinInProgressAllowed` | `0x180e97b80` |  |
| 882 | `EOS_SessionModification_SetMaxPlayers` | `0x180e97bf0` |  |
| 883 | `EOS_SessionModification_SetPermissionLevel` | `0x180e97b10` |  |
| 884 | `EOS_SessionSearch_CopySearchResultByIndex` | `0x180e98490` |  |
| 885 | `EOS_SessionSearch_Find` | `0x180e98360` |  |
| 886 | `EOS_SessionSearch_GetSearchResultCount` | `0x180e98420` |  |
| 887 | `EOS_SessionSearch_Release` | `0x1810412e0` |  |
| 888 | `EOS_SessionSearch_RemoveParameter` | `0x180e98280` |  |
| 889 | `EOS_SessionSearch_SetMaxResults` | `0x180e982f0` |  |
| 890 | `EOS_SessionSearch_SetParameter` | `0x180e98210` |  |
| 891 | `EOS_SessionSearch_SetSessionId` | `0x180e98130` |  |
| 892 | `EOS_SessionSearch_SetTargetUserId` | `0x180e981a0` |  |
| 893 | `EOS_Sessions_AddNotifyJoinSessionAccepted` | `0x180e97530` |  |
| 894 | `EOS_Sessions_AddNotifyLeaveSessionRequested` | `0x180e97850` |  |
| 895 | `EOS_Sessions_AddNotifySendSessionNativeInviteRequested` | `0x180e97940` |  |
| 896 | `EOS_Sessions_AddNotifySessionInviteAccepted` | `0x180e97350` |  |
| 897 | `EOS_Sessions_AddNotifySessionInviteReceived` | `0x180e97260` |  |
| 898 | `EOS_Sessions_AddNotifySessionInviteRejected` | `0x180e97440` |  |
| 899 | `EOS_Sessions_CopyActiveSessionHandle` | `0x180e971f0` |  |
| 900 | `EOS_Sessions_CopySessionHandleByInviteId` | `0x180e97620` |  |
| 901 | `EOS_Sessions_CopySessionHandleByUiEventId` | `0x180e97690` |  |
| 902 | `EOS_Sessions_CopySessionHandleForPresence` | `0x180e97700` |  |
| 903 | `EOS_Sessions_CreateSessionModification` | `0x180e96830` |  |
| 904 | `EOS_Sessions_CreateSessionSearch` | `0x180e97180` |  |
| 905 | `EOS_Sessions_DestroySession` | `0x180e969d0` |  |
| 906 | `EOS_Sessions_DumpSessionState` | `0x180e977e0` |  |
| 907 | `EOS_Sessions_EndSession` | `0x180e96c10` |  |
| 908 | `EOS_Sessions_GetInviteCount` | `0x180e970a0` |  |
| 909 | `EOS_Sessions_GetInviteIdByIndex` | `0x180e97110` |  |
| 910 | `EOS_Sessions_IsUserInSession` | `0x180e97770` |  |
| 911 | `EOS_Sessions_JoinSession` | `0x180e96a90` |  |
| 912 | `EOS_Sessions_QueryInvites` | `0x180e96fe0` |  |
| 913 | `EOS_Sessions_RegisterPlayers` | `0x180e96cd0` |  |
| 914 | `EOS_Sessions_RejectInvite` | `0x180e96f20` |  |
| 915 | `EOS_Sessions_RemoveNotifyJoinSessionAccepted` | `0x180e975c0` |  |
| 916 | `EOS_Sessions_RemoveNotifyLeaveSessionRequested` | `0x180e978e0` |  |
| 917 | `EOS_Sessions_RemoveNotifySendSessionNativeInviteRequested` | `0x180e979d0` |  |
| 918 | `EOS_Sessions_RemoveNotifySessionInviteAccepted` | `0x180e973e0` |  |
| 919 | `EOS_Sessions_RemoveNotifySessionInviteReceived` | `0x180e972f0` |  |
| 920 | `EOS_Sessions_RemoveNotifySessionInviteRejected` | `0x180e974d0` |  |
| 921 | `EOS_Sessions_SendInvite` | `0x180e96e60` |  |
| 922 | `EOS_Sessions_StartSession` | `0x180e96b50` |  |
| 923 | `EOS_Sessions_UnregisterPlayers` | `0x180e96da0` |  |
| 924 | `EOS_Sessions_UpdateSession` | `0x180e96910` |  |
| 925 | `EOS_Sessions_UpdateSessionModification` | `0x180e968a0` |  |
| 926 | `EOS_Shutdown` | `0x180beb5d0` |  |
| 927 | `EOS_Stats_CopyStatByIndex` | `0x180e986f0` |  |
| 928 | `EOS_Stats_CopyStatByName` | `0x180e98760` |  |
| 929 | `EOS_Stats_GetStatsCount` | `0x180e98680` |  |
| 930 | `EOS_Stats_IngestStat` | `0x180e98500` |  |
| 931 | `EOS_Stats_QueryStats` | `0x180e985c0` |  |
| 932 | `EOS_Stats_Stat_Release` | `0x1814e46f0` |  |
| 933 | `EOS_TextChatClient_FN_AddConversationMembers` | `0x180e9a250` |  |
| 934 | `EOS_TextChatClient_FN_AddNotifyConversationActivated` | `0x180e994e0` |  |
| 935 | `EOS_TextChatClient_FN_AddNotifyConversationCreated` | `0x180e989a0` |  |
| 936 | `EOS_TextChatClient_FN_AddNotifyConversationDeactivated` | `0x180e993f0` |  |
| 937 | `EOS_TextChatClient_FN_AddNotifyConversationDeleted` | `0x180e98a90` |  |
| 938 | `EOS_TextChatClient_FN_AddNotifyConversationTitleChange` | `0x180e98f40` |  |
| 939 | `EOS_TextChatClient_FN_AddNotifyInviteRead` | `0x180e99300` |  |
| 940 | `EOS_TextChatClient_FN_AddNotifyInviteRejected` | `0x180e99210` |  |
| 941 | `EOS_TextChatClient_FN_AddNotifyMembersJoin` | `0x180e98b80` |  |
| 942 | `EOS_TextChatClient_FN_AddNotifyMembersLeft` | `0x180e98c70` |  |
| 943 | `EOS_TextChatClient_FN_AddNotifyMessageDeleted` | `0x180e996c0` |  |
| 944 | `EOS_TextChatClient_FN_AddNotifyMessageRedacted` | `0x180e997b0` |  |
| 945 | `EOS_TextChatClient_FN_AddNotifyNewChildConversationCreated` | `0x180e995d0` |  |
| 946 | `EOS_TextChatClient_FN_AddNotifyNewConversationMessage` | `0x180e98e50` |  |
| 947 | `EOS_TextChatClient_FN_AddNotifyNewDirectMessage` | `0x180e98d60` |  |
| 948 | `EOS_TextChatClient_FN_AddNotifyNewInvite` | `0x180e99120` |  |
| 949 | `EOS_TextChatClient_FN_AddNotifyPlatformFriendshipCheckReceived` | `0x180e9a770` |  |
| 950 | `EOS_TextChatClient_FN_AddNotifyReportabilityChange` | `0x180e99030` |  |
| 951 | `EOS_TextChatClient_FN_ChangeConversationTitle` | `0x180e9a190` |  |
| 952 | `EOS_TextChatClient_FN_ClearConversationDetailsCache` | `0x180e9a620` |  |
| 953 | `EOS_TextChatClient_FN_ClearConversationMessagesCache` | `0x180e9a700` |  |
| 954 | `EOS_TextChatClient_FN_ClearDirectMessageConversationDetailsCache` | `0x180e9a690` |  |
| 955 | `EOS_TextChatClient_FN_ClearPersistentConversationsInfoCache` | `0x180e9a5b0` |  |
| 956 | `EOS_TextChatClient_FN_ConfirmPlatformFriendship` | `0x180e9a860` |  |
| 957 | `EOS_TextChatClient_FN_ConversationDetails_Release` | `0x1815981f0` |  |
| 958 | `EOS_TextChatClient_FN_ConversationMessage_Release` | `0x181598370` |  |
| 959 | `EOS_TextChatClient_FN_CopyConversationDetailsByConversationId` | `0x180e99d30` |  |
| 960 | `EOS_TextChatClient_FN_CopyConversationMessageByIndex` | `0x180e9a020` |  |
| 961 | `EOS_TextChatClient_FN_CopyDirectMessageConversationDetailsByUserId` | `0x180e99e70` |  |
| 962 | `EOS_TextChatClient_FN_CopyPersistentConversationsInfoByConversationId` | `0x180e99a50` |  |
| 963 | `EOS_TextChatClient_FN_CopyPersistentConversationsInfoByIndex` | `0x180e999e0` |  |
| 964 | `EOS_TextChatClient_FN_CreateConversation` | `0x180e9a090` |  |
| 965 | `EOS_TextChatClient_FN_GetConversationMessageCount` | `0x180e99fb0` |  |
| 966 | `EOS_TextChatClient_FN_GetPersistentConversationsInfoCount` | `0x180e99970` |  |
| 967 | `EOS_TextChatClient_FN_PersistentConversationInfo_Release` | `0x181598050` |  |
| 968 | `EOS_TextChatClient_FN_QueryConversationDetails` | `0x180e99c60` |  |
| 969 | `EOS_TextChatClient_FN_QueryConversationMessages` | `0x180e99ee0` |  |
| 970 | `EOS_TextChatClient_FN_QueryDirectMessageConversationDetails` | `0x180e99da0` |  |
| 971 | `EOS_TextChatClient_FN_QueryDirectMessagePersistentConversationInfo` | `0x180e99b90` |  |
| 972 | `EOS_TextChatClient_FN_QueryPersistentConversationInfo` | `0x180e99ac0` |  |
| 973 | `EOS_TextChatClient_FN_QueryPersistentConversationsInfo` | `0x180e998a0` |  |
| 974 | `EOS_TextChatClient_FN_QueryUserConversationSummary` | `0x180e9a920` |  |
| 975 | `EOS_TextChatClient_FN_RemoveConversationMember` | `0x180e9a350` |  |
| 976 | `EOS_TextChatClient_FN_RemoveNotifyConversationActivated` | `0x180e99570` |  |
| 977 | `EOS_TextChatClient_FN_RemoveNotifyConversationCreated` | `0x180e98a30` |  |
| 978 | `EOS_TextChatClient_FN_RemoveNotifyConversationDeactivated` | `0x180e99480` |  |
| 979 | `EOS_TextChatClient_FN_RemoveNotifyConversationDeleted` | `0x180e98b20` |  |
| 980 | `EOS_TextChatClient_FN_RemoveNotifyConversationTitleChange` | `0x180e98fd0` |  |
| 981 | `EOS_TextChatClient_FN_RemoveNotifyInviteRead` | `0x180e99390` |  |
| 982 | `EOS_TextChatClient_FN_RemoveNotifyInviteRejected` | `0x180e992a0` |  |
| 983 | `EOS_TextChatClient_FN_RemoveNotifyMembersJoin` | `0x180e98c10` |  |
| 984 | `EOS_TextChatClient_FN_RemoveNotifyMembersLeft` | `0x180e98d00` |  |
| 985 | `EOS_TextChatClient_FN_RemoveNotifyMessageDeleted` | `0x180e99750` |  |
| 986 | `EOS_TextChatClient_FN_RemoveNotifyMessageRedacted` | `0x180e99840` |  |
| 987 | `EOS_TextChatClient_FN_RemoveNotifyNewChildConversationCreated` | `0x180e99660` |  |
| 988 | `EOS_TextChatClient_FN_RemoveNotifyNewConversationMessage` | `0x180e98ee0` |  |
| 989 | `EOS_TextChatClient_FN_RemoveNotifyNewDirectMessage` | `0x180e98df0` |  |
| 990 | `EOS_TextChatClient_FN_RemoveNotifyNewInvite` | `0x180e991b0` |  |
| 991 | `EOS_TextChatClient_FN_RemoveNotifyPlatformFriendshipCheckReceived` | `0x180e9a800` |  |
| 992 | `EOS_TextChatClient_FN_RemoveNotifyReportabilityChange` | `0x180e990c0` |  |
| 993 | `EOS_TextChatClient_FN_SendConversationMessage` | `0x180e987d0` |  |
| 994 | `EOS_TextChatClient_FN_SendDirectMessage` | `0x180e988b0` |  |
| 995 | `EOS_TextChatClient_FN_UpdateInvite` | `0x180e9a4e0` |  |
| 996 | `EOS_TextChatClient_FN_UpdateLastReadMessage` | `0x180e9a410` |  |
| 997 | `EOS_TextChatServer_FN_AddConversationMembers` | `0x180e9ab70` |  |
| 998 | `EOS_TextChatServer_FN_CreateConversation` | `0x180e9a9f0` |  |
| 999 | `EOS_TextChatServer_FN_DeleteConversation` | `0x180e9aab0` |  |
| 1000 | `EOS_TextChatServer_FN_RemoveConversationMembers` | `0x180e9ac40` |  |
| 1001 | `EOS_TextToSpeech_GetMaxMessageLength` | `0x180e9ae60` |  |
| 1002 | `EOS_TextToSpeech_GetSpeechChunk` | `0x180e9adf0` |  |
| 1003 | `EOS_TextToSpeech_RequestSpeechSynthesis` | `0x180e9ad80` |  |
| 1004 | `EOS_TextToSpeech_SynthesizeSpeech` | `0x180e9ad10` |  |
| 1005 | `EOS_TitleStorageFileTransferRequest_CancelRequest` | `0x180e9b390` |  |
| 1006 | `EOS_TitleStorageFileTransferRequest_GetFileRequestState` | `0x180e9b2c0` |  |
| 1007 | `EOS_TitleStorageFileTransferRequest_GetFilename` | `0x180e9b320` |  |
| 1008 | `EOS_TitleStorageFileTransferRequest_Release` | `0x181615700` |  |
| 1009 | `EOS_TitleStorage_CopyFileMetadataAtIndex` | `0x180e9b130` |  |
| 1010 | `EOS_TitleStorage_CopyFileMetadataByFilename` | `0x180e9b050` |  |
| 1011 | `EOS_TitleStorage_DeleteCache` | `0x180e9b230` |  |
| 1012 | `EOS_TitleStorage_FileMetadata_Release` | `0x1812305f0` |  |
| 1013 | `EOS_TitleStorage_GetFileMetadataCount` | `0x180e9b0c0` |  |
| 1014 | `EOS_TitleStorage_QueryFile` | `0x180e9aed0` |  |
| 1015 | `EOS_TitleStorage_QueryFileList` | `0x180e9af90` |  |
| 1016 | `EOS_TitleStorage_ReadFile` | `0x180e9b1a0` |  |
| 1017 | `EOS_UI_AcknowledgeEventId` | `0x180e9ba90` |  |
| 1018 | `EOS_UI_AddNotifyDisplaySettingsUpdated` | `0x180e9b650` |  |
| 1019 | `EOS_UI_AddNotifyFocusChanged` | `0x180e9c270` |  |
| 1020 | `EOS_UI_AddNotifyLoseFocusRequested` | `0x180e9c360` |  |
| 1021 | `EOS_UI_AddNotifyMemoryMonitor` | `0x180e9be40` |  |
| 1022 | `EOS_UI_AddNotifyOnScreenKeyboardRequested` | `0x180e9c700` |  |
| 1023 | `EOS_UI_AddNotifyPopupWindowCreated` | `0x180e9c5a0` |  |
| 1024 | `EOS_UI_ConfigureOnScreenKeyboard` | `0x180e9c690` |  |
| 1025 | `EOS_UI_GetFriendsExclusiveInput` | `0x180e9b5e0` |  |
| 1026 | `EOS_UI_GetFriendsVisible` | `0x180e9b570` |  |
| 1027 | `EOS_UI_GetNotificationLocationPreference` | `0x180e9ba30` |  |
| 1028 | `EOS_UI_GetToggleFriendsButton` | `0x180e9b8f0` |  |
| 1029 | `EOS_UI_GetToggleFriendsKey` | `0x180e9b7b0` |  |
| 1030 | `EOS_UI_HideFriends` | `0x180e9b4b0` |  |
| 1031 | `EOS_UI_IsSocialOverlayPaused` | `0x180e9bdd0` |  |
| 1032 | `EOS_UI_IsValidButtonCombination` | `0x180e9b960` |  |
| 1033 | `EOS_UI_IsValidKeyCombination` | `0x180e9b820` |  |
| 1034 | `EOS_UI_PauseSocialOverlay` | `0x180e9bd60` |  |
| 1035 | `EOS_UI_PrePresent` | `0x180e9bb70` |  |
| 1036 | `EOS_UI_PromptVoiceTerms` | `0x180e9bff0` |  |
| 1037 | `EOS_UI_RemoveNotifyDisplaySettingsUpdated` | `0x180e9b6e0` |  |
| 1038 | `EOS_UI_RemoveNotifyFocusChanged` | `0x180e9c300` |  |
| 1039 | `EOS_UI_RemoveNotifyLoseFocusRequested` | `0x180e9c3f0` |  |
| 1040 | `EOS_UI_RemoveNotifyMemoryMonitor` | `0x180e9bed0` |  |
| 1041 | `EOS_UI_RemoveNotifyOnScreenKeyboardRequested` | `0x180e9c790` |  |
| 1042 | `EOS_UI_RemoveNotifyPopupWindowCreated` | `0x180e9c630` |  |
| 1043 | `EOS_UI_ReportInputState` | `0x180e9bb00` |  |
| 1044 | `EOS_UI_SetDisplayPreference` | `0x180e9b9c0` |  |
| 1045 | `EOS_UI_SetFocus` | `0x180e9c450` |  |
| 1046 | `EOS_UI_SetMainWindow` | `0x180e9c4c0` |  |
| 1047 | `EOS_UI_SetMode` | `0x180e9c190` |  |
| 1048 | `EOS_UI_SetScaleOverride` | `0x180e9c120` |  |
| 1049 | `EOS_UI_SetToggleFriendsButton` | `0x180e9b880` |  |
| 1050 | `EOS_UI_SetToggleFriendsKey` | `0x180e9b740` |  |
| 1051 | `EOS_UI_SetWindowMargin` | `0x180e9c530` |  |
| 1052 | `EOS_UI_ShowBlockPlayer` | `0x180e9bbe0` |  |
| 1053 | `EOS_UI_ShowFriends` | `0x180e9b3f0` |  |
| 1054 | `EOS_UI_ShowNativeProfile` | `0x180e9bf30` |  |
| 1055 | `EOS_UI_ShowReportPlayer` | `0x180e9bca0` |  |
| 1056 | `EOS_UI_ShowReportVoice` | `0x180e9c060` |  |
| 1057 | `EOS_UI_UpdateElements` | `0x180e9c200` |  |
| 1058 | `EOS_UserInfo_BestDisplayName_Release` | `0x18162f7d0` |  |
| 1059 | `EOS_UserInfo_CopyBestDisplayName` | `0x180e9cc80` |  |
| 1060 | `EOS_UserInfo_CopyBestDisplayNameWithPlatform` | `0x180e9ccf0` |  |
| 1061 | `EOS_UserInfo_CopyExternalUserInfoByAccountId` | `0x180e9cc10` |  |
| 1062 | `EOS_UserInfo_CopyExternalUserInfoByAccountType` | `0x180e9cba0` |  |
| 1063 | `EOS_UserInfo_CopyExternalUserInfoByIndex` | `0x180e9cb30` |  |
| 1064 | `EOS_UserInfo_CopyUserInfo` | `0x180e9ca50` |  |
| 1065 | `EOS_UserInfo_ExternalUserInfo_Release` | `0x18162f740` |  |
| 1066 | `EOS_UserInfo_GetExternalUserInfoCount` | `0x180e9cac0` |  |
| 1067 | `EOS_UserInfo_GetLocalPlatformType` | `0x180e9cd60` |  |
| 1068 | `EOS_UserInfo_QueryUserInfo` | `0x180e9c7f0` |  |
| 1069 | `EOS_UserInfo_QueryUserInfoByDisplayName` | `0x180e9c8b0` |  |
| 1070 | `EOS_UserInfo_QueryUserInfoByExternalAccount` | `0x180e9c980` |  |
| 1071 | `EOS_UserInfo_Release` | `0x18162f680` |  |
| 1072 | `EOS_Weblinks_AddNotifyWeblinkInviteReceived` | `0x180e9d090` |  |
| 1073 | `EOS_Weblinks_CreateWeblinkSession` | `0x180e9d180` |  |
| 1074 | `EOS_Weblinks_RemoveNotifyWeblinkInviteReceived` | `0x180e9d120` |  |
| 1075 | `EOS_WorldInventory_Close` | `0x180e9d500` |  |
| 1076 | `EOS_WorldInventory_CopyVersionMetadataByIndex` | `0x180e9d7c0` |  |
| 1077 | `EOS_WorldInventory_GetVersionMetadataCount` | `0x180e9d750` |  |
| 1078 | `EOS_WorldInventory_Open` | `0x180e9d240` |  |
| 1079 | `EOS_WorldInventory_OpenPlayer` | `0x180e9d410` |  |
| 1080 | `EOS_WorldInventory_OpenTile` | `0x180e9d320` |  |
| 1081 | `EOS_WorldInventory_QueryVersionMetadata` | `0x180e9d680` |  |
| 1082 | `EOS_WorldInventory_SetAdditionalSessionAuth` | `0x180e9d8f0` |  |
| 1083 | `EOS_WorldInventory_SetAdditionalSessionUserAuth` | `0x180e9d960` |  |
| 1084 | `EOS_WorldInventory_VersionMetadata_Release` | `0x180f58c60` |  |
| 1085 | `EOS_WorldInventory_Write` | `0x180e9d830` |  |
| 1086 | `EOS_WorldInventory_WriteTransaction` | `0x180e9d5c0` |  |

### Imports

#### `ADVAPI32.dll` (33 imports)

| hint | name / ordinal |
|---:|---|
| 409 | `LookupPrivilegeValueA` |
| 646 | `RegOpenKeyExW` |
| 597 | `RegCloseKey` |
| 675 | `RegSetValueExW` |
| 606 | `RegCreateKeyExW` |
| 237 | `DeregisterEventSource` |
| 698 | `ReportEventW` |
| 680 | `RegisterEventSourceW` |
| 659 | `RegQueryValueExW` |
| 358 | `GetUserNameW` |
| 194 | `CryptAcquireContextW` |
| 220 | `CryptReleaseContext` |
| 186 | `CredWriteW` |
| 200 | `CryptDestroyKey` |
| 221 | `CryptSetHashParam` |
| 215 | `CryptGetProvParam` |
| 216 | `CryptGetUserKey` |
| 150 | `CredDeleteW` |
| 156 | `CredFree` |
| 175 | `CredReadW` |
| 208 | `CryptExportKey` |
| 203 | `CryptEncrypt` |
| 219 | `CryptImportKey` |
| 217 | `CryptHashData` |
| 213 | `CryptGetHashParam` |
| 193 | `CryptAcquireContextA` |
| 31 | `AdjustTokenPrivileges` |
| 527 | `OpenProcessToken` |
| 207 | `CryptEnumProvidersW` |
| 229 | `CryptSignHashW` |
| 199 | `CryptDestroyHash` |
| 196 | `CryptCreateHash` |
| 197 | `CryptDecrypt` |

#### `CRYPT32.dll` (20 imports)

| hint | name / ordinal |
|---:|---|
| 61 | `CertFreeCertificateChain` |
| 62 | `CertFreeCertificateChainEngine` |
| 75 | `CertGetNameStringW` |
| 91 | `CertOpenSystemStoreW` |
| 44 | `CertEnumCertificatesInStore` |
| 18 | `CertCloseStore` |
| 89 | `CertOpenStore` |
| 53 | `CertFindCertificateInStore` |
| 37 | `CertDuplicateCertificateContext` |
| 64 | `CertFreeCertificateContext` |
| 70 | `CertGetCertificateContextProperty` |
| 222 | `CryptStringToBinaryA` |
| 292 | `PFXImportCertStore` |
| 131 | `CryptDecodeObjectEx` |
| 4 | `CertAddCertificateContextToStore` |
| 55 | `CertFindExtension` |
| 74 | `CertGetNameStringA` |
| 197 | `CryptQueryObject` |
| 27 | `CertCreateCertificateChainEngine` |
| 69 | `CertGetCertificateChain` |

#### `GDI32.dll` (3 imports)

| hint | name / ordinal |
|---:|---|
| 401 | `DeleteDC` |
| 742 | `GetTextExtentPoint32W` |
| 49 | `CreateCompatibleDC` |

#### `IPHLPAPI.DLL` (1 imports)

| hint | name / ordinal |
|---:|---|
| 69 | `GetAdaptersAddresses` |

#### `KERNEL32.dll` (154 imports)

| hint | name / ordinal |
|---:|---|
| 1399 | `SetLastError` |
| 511 | `GetCommandLineW` |
| 644 | `GetFullPathNameW` |
| 672 | `GetModuleFileNameW` |
| 1014 | `LoadLibraryW` |
| 270 | `CreateThread` |
| 732 | `GetProcAddress` |
| 1025 | `LocalFree` |
| 676 | `GetModuleHandleW` |
| 1438 | `SetThreadErrorMode` |
| 1513 | `TlsAlloc` |
| 1514 | `TlsFree` |
| 899 | `HeapSetInformation` |
| 1394 | `SetHandleInformation` |
| 1572 | `WaitForSingleObject` |
| 577 | `GetCurrentProcessId` |
| 576 | `GetCurrentProcess` |
| 229 | `CreateFileW` |
| 623 | `GetFileAttributesW` |
| 1175 | `RaiseException` |
| 216 | `CreateEventW` |
| 1279 | `ResetEvent` |
| 1383 | `SetFilePointer` |
| 631 | `GetFileSizeEx` |
| 401 | `FileTimeToSystemTime` |
| 1491 | `SystemTimeToFileTime` |
| 1178 | `ReOpenFile` |
| 455 | `FlushFileBuffers` |
| 1365 | `SetEndOfFile` |
| 1041 | `MapViewOfFile` |
| 1533 | `UnmapViewOfFile` |
| 620 | `GetFileAttributesExW` |
| 309 | `DeleteFileW` |
| 1054 | `MoveFileW` |
| 1378 | `SetFileAttributesW` |
| 1387 | `SetFileTime` |
| 635 | `GetFinalPathNameByHandleW` |
| 226 | `CreateFileMappingW` |
| 211 | `CreateDirectoryW` |
| 1266 | `RemoveDirectoryW` |
| 423 | `FindFirstFileW` |
| 435 | `FindNextFileW` |
| 412 | `FindClose` |
| 880 | `GlobalMemoryStatusEx` |
| 986 | `K32GetProcessMemoryInfo` |
| 787 | `GetSystemInfo` |
| 1561 | `VirtualProtect` |
| 1555 | `VirtualAlloc` |
| 1558 | `VirtualFree` |
| 1550 | `VerSetConditionMask` |
| 1554 | `VerifyVersionInfoW` |
| 689 | `GetNativeSystemInfo` |
| 849 | `GetVersionExW` |
| 1258 | `ReleaseSRWLockShared` |
| 611 | `GetEnvironmentVariableW` |
| 1369 | `SetEnvironmentVariableW` |
| 1098 | `OutputDebugStringW` |
| 580 | `GetCurrentThread` |
| 661 | `GetLogicalProcessorInformationEx` |
| 710 | `GetOverlappedResult` |
| 1631 | `WriteFile` |
| 1192 | `ReadFile` |
| 675 | `GetModuleHandleExW` |
| 467 | `FreeLibrary` |
| 257 | `CreateProcessW` |
| 279 | `CreateToolhelp32Snapshot` |
| 1118 | `Process32FirstW` |
| 1120 | `Process32NextW` |
| 1435 | `SetThreadAffinityMask` |
| 1515 | `TlsGetValue` |
| 1153 | `QueryPerformanceFrequency` |
| 770 | `GetStdHandle` |
| 569 | `GetCurrentDirectoryW` |
| 808 | `GetTempPathW` |
| 665 | `GetLongPathNameW` |
| 1490 | `SwitchToThread` |
| 1479 | `Sleep` |
| 1371 | `SetEvent` |
| 1446 | `SetThreadPriority` |
| 1488 | `SuspendThread` |
| 1286 | `ResumeThread` |
| 1107 | `PeekNamedPipe` |
| 1259 | `ReleaseSemaphore` |
| 653 | `GetLocalTime` |
| 791 | `GetSystemTime` |
| 749 | `GetProcessTimes` |
| 793 | `GetSystemTimeAsFileTime` |
| 1570 | `WaitForMultipleObjects` |
| 1523 | `TryEnterCriticalSection` |
| 1611 | `WideCharToMultiByte` |
| 292 | `DebugBreak` |
| 462 | `FormatMessageA` |
| 1097 | `OutputDebugStringA` |
| 1093 | `OpenThread` |
| 673 | `GetModuleHandleA` |
| 1162 | `QueueUserAPC` |
| 815 | `GetThreadId` |
| 1058 | `MultiByteToWideChar` |
| 913 | `InitializeConditionVariable` |
| 1580 | `WakeAllConditionVariable` |
| 1481 | `SleepConditionVariableSRW` |
| 813 | `GetThreadGroupAffinity` |
| 909 | `InitOnceBeginInitialize` |
| 910 | `InitOnceComplete` |
| 1581 | `WakeConditionVariable` |
| 660 | `GetLogicalProcessorInformation` |
| 917 | `InitializeCriticalSectionAndSpinCount` |
| 1489 | `SwitchToFiber` |
| 303 | `DeleteFiber` |
| 217 | `CreateFiber` |
| 633 | `GetFileType` |
| 1303 | `RtlVirtualUnwind` |
| 184 | `ConvertFiberToThread` |
| 187 | `ConvertThreadToFiber` |
| 1011 | `LoadLibraryA` |
| 548 | `GetConsoleMode` |
| 1342 | `SetConsoleMode` |
| 1179 | `ReadConsoleA` |
| 1189 | `ReadConsoleW` |
| 449 | `FlsAlloc` |
| 453 | `FlsSetValue` |
| 650 | `GetLargePageMinimum` |
| 1565 | `VirtualUnlock` |
| 610 | `GetEnvironmentVariableA` |
| 827 | `GetTickCount` |
| 918 | `InitializeCriticalSectionEx` |
| 783 | `GetSystemDirectoryA` |
| 1573 | `WaitForSingleObjectEx` |
| 1482 | `SleepEx` |
| 1050 | `MoveFileExA` |
| 221 | `CreateFileA` |
| 630 | `GetFileSize` |
| 1384 | `SetFilePointerEx` |
| 1480 | `SleepConditionVariableCS` |
| 261 | `CreateSemaphoreA` |
| 1563 | `VirtualQuery` |
| 1012 | `LoadLibraryExA` |
| 156 | `CloseHandle` |
| 463 | `FormatMessageW` |
| 0 | `AcquireSRWLockExclusive` |
| 1257 | `ReleaseSRWLockExclusive` |
| 922 | `InitializeSRWLock` |
| 581 | `GetCurrentThreadId` |
| 1152 | `QueryPerformanceCounter` |
| 302 | `DeleteCriticalSection` |
| 1355 | `SetCriticalSectionSpinCount` |
| 916 | `InitializeCriticalSection` |
| 1007 | `LeaveCriticalSection` |
| 342 | `EnterCriticalSection` |
| 921 | `InitializeSListHead` |
| 1517 | `TlsSetValue` |
| 652 | `GetLastError` |
| 614 | `GetExitCodeProcess` |
| 1 | `AcquireSRWLockShared` |

#### `MSVCP140.dll` (45 imports)

| hint | name / ordinal |
|---:|---|
| 674 | `?cerr@std@@3V?$basic_ostream@DU?$char_traits@D@std@@@1@A` |
| 316 | `??_7?$basic_ostream@DU?$char_traits@D@std@@@std@@6B@` |
| 655 | `?_Xout_of_range@std@@YAXPEBD@Z` |
| 1424 | `_Query_perf_counter` |
| 654 | `?_Xlength_error@std@@YAXPEBD@Z` |
| 604 | `?_Raise_handler@std@@3P6AXAEBVexception@stdext@@@ZEA` |
| 1307 | `?uflow@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAAHXZ` |
| 1425 | `_Query_perf_frequency` |
| 47 | `??0?$basic_streambuf@DU?$char_traits@D@std@@@std@@IEAA@XZ` |
| 580 | `?_Osfx@?$basic_ostream@DU?$char_traits@D@std@@@std@@QEAAXXZ` |
| 1221 | `?setstate@?$basic_ios@DU?$char_traits@D@std@@@std@@QEAAXH_N@Z` |
| 12 | `??0?$basic_ios@DU?$char_traits@D@std@@@std@@IEAA@XZ` |
| 1246 | `?sputc@?$basic_streambuf@DU?$char_traits@D@std@@@std@@QEAAHD@Z` |
| 1249 | `?sputn@?$basic_streambuf@DU?$char_traits@D@std@@@std@@QEAA_JPEBD_J@Z` |
| 137 | `??1?$basic_streambuf@DU?$char_traits@D@std@@@std@@UEAA@XZ` |
| 1347 | `?xsgetn@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAA_JPEAD_J@Z` |
| 1350 | `?xsputn@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAA_JPEBD_J@Z` |
| 1205 | `?setbuf@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAAPEAV12@PEAD_J@Z` |
| 1277 | `?sync@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAAHXZ` |
| 1014 | `?imbue@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAAXAEBVlocale@2@@Z` |
| 256 | `??6?$basic_ostream@DU?$char_traits@D@std@@@std@@QEAAAEAV01@I@Z` |
| 1412 | `_Mtx_init_in_situ` |
| 1360 | `_Cnd_init_in_situ` |
| 1357 | `_Cnd_destroy_in_situ` |
| 1409 | `_Mtx_destroy_in_situ` |
| 1413 | `_Mtx_lock` |
| 1355 | `_Cnd_broadcast` |
| 1417 | `_Mtx_unlock` |
| 629 | `?_Throw_Cpp_error@std@@YAXH@Z` |
| 1460 | `_Thrd_id` |
| 1365 | `_Cnd_wait` |
| 1484 | `_Xtime_get_ticks` |
| 37 | `??0?$basic_ostream@DU?$char_traits@D@std@@@std@@QEAA@PEAV?$basic_streambuf@DU?$char_traits@D@std@@@1@_N@Z` |
| 1407 | `_Mtx_current_owns` |
| 1363 | `_Cnd_timedwait` |
| 1237 | `?showmanyc@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAA_JXZ` |
| 639 | `?_Unlock@?$basic_streambuf@DU?$char_traits@D@std@@@std@@UEAAXXZ` |
| 552 | `?_Lock@?$basic_streambuf@DU?$char_traits@D@std@@@std@@UEAAXXZ` |
| 652 | `?_Xbad_function_call@std@@YAXXZ` |
| 125 | `??1?$basic_ios@DU?$char_traits@D@std@@@std@@UEAA@XZ` |
| 872 | `?flush@?$basic_ostream@DU?$char_traits@D@std@@@std@@QEAAAEAV12@XZ` |
| 119 | `??0ios_base@std@@IEAA@XZ` |
| 1026 | `?init@?$basic_ios@DU?$char_traits@D@std@@@std@@IEAAXPEAV?$basic_streambuf@DU?$char_traits@D@std@@@2@_N@Z` |
| 1230 | `?setw@std@@YA?AU?$_Smanip@_J@1@_J@Z` |
| 172 | `??1ios_base@std@@UEAA@XZ` |

#### `SHELL32.dll` (3 imports)

| hint | name / ordinal |
|---:|---|
| 9 | `CommandLineToArgvW` |
| 432 | `ShellExecuteW` |
| 346 | `SHGetKnownFolderPath` |

#### `USER32.dll` (25 imports)

| hint | name / ordinal |
|---:|---|
| 468 | `GetSystemMetrics` |
| 341 | `GetDlgItem` |
| 919 | `SetWindowPos` |
| 842 | `SetDlgItemTextW` |
| 509 | `GetWindowRect` |
| 797 | `ScreenToClient` |
| 924 | `SetWindowTextW` |
| 478 | `GetTopWindow` |
| 847 | `SetForegroundWindow` |
| 762 | `RegisterHotKey` |
| 990 | `UnregisterHotKey` |
| 247 | `EndDialog` |
| 189 | `DialogBoxParamW` |
| 664 | `MessageBoxW` |
| 259 | `EnumDisplayDevicesW` |
| 485 | `GetUserObjectInformationW` |
| 443 | `GetProcessWindowStation` |
| 901 | `SetTimer` |
| 606 | `KillTimer` |
| 192 | `DispatchMessageW` |
| 977 | `TranslateMessage` |
| 672 | `MsgWaitForMultipleObjectsEx` |
| 702 | `PostThreadMessageW` |
| 334 | `GetDesktopWindow` |
| 695 | `PeekMessageW` |

#### `VCRUNTIME140.dll` (16 imports)

| hint | name / ordinal |
|---:|---|
| 54 | `_purecall` |
| 70 | `wcsstr` |
| 65 | `strrchr` |
| 68 | `wcschr` |
| 66 | `strstr` |
| 69 | `wcsrchr` |
| 62 | `memset` |
| 60 | `memcpy` |
| 61 | `memmove` |
| 58 | `memchr` |
| 59 | `memcmp` |
| 57 | `longjmp` |
| 37 | `__std_type_info_destroy_list` |
| 64 | `strchr` |
| 8 | `__C_specific_handler` |
| 29 | `__intrinsic_setjmp` |

#### `VCRUNTIME140_1.dll` (1 imports)

| hint | name / ordinal |
|---:|---|
| 0 | `__CxxFrameHandler4` |

#### `VERSION.dll` (3 imports)

| hint | name / ordinal |
|---:|---|
| 8 | `GetFileVersionInfoW` |
| 7 | `GetFileVersionInfoSizeW` |
| 16 | `VerQueryValueW` |

#### `WINHTTP.dll` (2 imports)

| hint | name / ordinal |
|---:|---|
| 38 | `WinHttpGetIEProxyConfigForCurrentUser` |
| 37 | `WinHttpGetDefaultProxyConfiguration` |

#### `WINMM.dll` (5 imports)

| hint | name / ordinal |
|---:|---|
| 140 | `timeSetEvent` |
| 135 | `timeEndPeriod` |
| 138 | `timeGetTime` |
| 139 | `timeKillEvent` |
| 134 | `timeBeginPeriod` |

#### `WINTRUST.dll` (3 imports)

| hint | name / ordinal |
|---:|---|
| 110 | `WTHelperProvDataFromStateData` |
| 105 | `WTHelperGetProvSignerFromChain` |
| 146 | `WinVerifyTrust` |

#### `WS2_32.dll` (45 imports)

| hint | name / ordinal |
|---:|---|
| None | `listen  (ord 13)` |
| 183 | `inet_pton` |
| 166 | `getaddrinfo` |
| None | `WSAStartup  (ord 115)` |
| None | `getpeername  (ord 5)` |
| None | `getsockname  (ord 6)` |
| None | `send  (ord 19)` |
| None | `socket  (ord 23)` |
| None | `ntohs  (ord 15)` |
| None | `connect  (ord 4)` |
| None | `gethostname  (ord 57)` |
| None | `recvfrom  (ord 17)` |
| None | `recv  (ord 16)` |
| None | `getsockopt  (ord 7)` |
| None | `htonl  (ord 8)` |
| None | `htons  (ord 9)` |
| None | `shutdown  (ord 22)` |
| None | `sendto  (ord 20)` |
| None | `ioctlsocket  (ord 10)` |
| 170 | `getnameinfo` |
| None | `setsockopt  (ord 21)` |
| 94 | `WSAWaitForMultipleEvents` |
| 47 | `WSAEventSelect` |
| 77 | `WSAResetEvent` |
| 44 | `WSAEnumNetworkEvents` |
| 83 | `WSASetEvent` |
| None | `WSASetLastError  (ord 112)` |
| None | `gethostbyname  (ord 52)` |
| None | `__WSAFDIsSet  (ord 151)` |
| None | `inet_addr  (ord 11)` |
| None | `getprotobyname  (ord 53)` |
| 20 | `WSAAddressToStringW` |
| 91 | `WSAStringToAddressW` |
| None | `ntohl  (ord 14)` |
| None | `select  (ord 18)` |
| None | `closesocket  (ord 3)` |
| 59 | `WSAIoctl` |
| None | `bind  (ord 2)` |
| 32 | `WSACloseEvent` |
| None | `WSAGetLastError  (ord 111)` |
| None | `WSACleanup  (ord 116)` |
| 182 | `inet_ntop` |
| 165 | `freeaddrinfo` |
| 37 | `WSACreateEvent` |
| None | `accept  (ord 1)` |

#### `api-ms-win-crt-conio-l1-1-0.dll` (1 imports)

| hint | name / ordinal |
|---:|---|
| 12 | `_cputs` |

#### `api-ms-win-crt-convert-l1-1-0.dll` (16 imports)

| hint | name / ordinal |
|---:|---|
| 99 | `strtoll` |
| 82 | `atoll` |
| 113 | `wcstombs` |
| 33 | `_strtoi64` |
| 101 | `strtoull` |
| 71 | `_wtoi` |
| 115 | `wcstoul` |
| 95 | `strtof` |
| 72 | `_wtoi64` |
| 97 | `strtol` |
| 62 | `_wcstoui64` |
| 69 | `_wtof` |
| 80 | `atoi` |
| 100 | `strtoul` |
| 54 | `_wcstoi64` |
| 107 | `wcstod` |

#### `api-ms-win-crt-environment-l1-1-0.dll` (1 imports)

| hint | name / ordinal |
|---:|---|
| 16 | `getenv` |

#### `api-ms-win-crt-filesystem-l1-1-0.dll` (7 imports)

| hint | name / ordinal |
|---:|---|
| 16 | `_fstat64` |
| 35 | `_unlink` |
| 31 | `_stat64` |
| 0 | `_access` |
| 32 | `_stat64i32` |
| 30 | `_stat32i64` |
| 64 | `rename` |

#### `api-ms-win-crt-heap-l1-1-0.dll` (8 imports)

| hint | name / ordinal |
|---:|---|
| 26 | `realloc` |
| 23 | `calloc` |
| 13 | `_heapchk` |
| 25 | `malloc` |
| 24 | `free` |
| 12 | `_get_heap_handle` |
| 0 | `_aligned_free` |
| 1 | `_aligned_malloc` |

#### `api-ms-win-crt-math-l1-1-0.dll` (37 imports)

| hint | name / ordinal |
|---:|---|
| 208 | `ldexp` |
| 182 | `expf` |
| 237 | `modf` |
| 183 | `expm1` |
| 180 | `exp2f` |
| 179 | `exp2` |
| 215 | `llround` |
| 254 | `pow` |
| 283 | `tanhf` |
| 225 | `log2f` |
| 230 | `logf` |
| 255 | `powf` |
| 266 | `roundf` |
| 203 | `frexp` |
| 20 | `_dpcomp` |
| 239 | `nan` |
| 265 | `round` |
| 281 | `tanf` |
| 145 | `cosf` |
| 16 | `_dclass` |
| 287 | `trunc` |
| 124 | `ceil` |
| 190 | `floor` |
| 178 | `exp` |
| 274 | `sin` |
| 144 | `cos` |
| 219 | `log10` |
| 33 | `_fdopen` |
| 125 | `ceilf` |
| 218 | `log` |
| 48 | `_isnan` |
| 220 | `log10f` |
| 41 | `_finite` |
| 191 | `floorf` |
| 25 | `_dtest` |
| 23 | `_dsign` |
| 74 | `acos` |

#### `api-ms-win-crt-multibyte-l1-1-0.dll` (4 imports)

| hint | name / ordinal |
|---:|---|
| 123 | `_mbsnbcmp` |
| 129 | `_mbsnbcpy` |
| 169 | `_mbspbrk` |
| 94 | `_mbschr` |

#### `api-ms-win-crt-runtime-l1-1-0.dll` (25 imports)

| hint | name / ordinal |
|---:|---|
| 34 | `_execute_onexit_table` |
| 100 | `strerror` |
| 54 | `_initterm` |
| 35 | `_exit` |
| 58 | `_invoke_watson` |
| 57 | `_invalid_parameter_noinfo_noreturn` |
| 30 | `_crt_atexit` |
| 97 | `raise` |
| 20 | `_beginthreadex` |
| 51 | `_initialize_narrow_environment` |
| 24 | `_configure_narrow_argv` |
| 84 | `abort` |
| 63 | `_seh_filter_dll` |
| 99 | `signal` |
| 55 | `_initterm_e` |
| 12 | `__sys_errlist` |
| 13 | `__sys_nerr` |
| 33 | `_errno` |
| 101 | `strerror_s` |
| 65 | `_set_abort_behavior` |
| 52 | `_initialize_onexit_table` |
| 32 | `_endthreadex` |
| 22 | `_cexit` |
| 85 | `exit` |
| 60 | `_register_onexit_function` |

#### `api-ms-win-crt-stdio-l1-1-0.dll` (28 imports)

| hint | name / ordinal |
|---:|---|
| 117 | `feof` |
| 98 | `_wfopen` |
| 7 | `__stdio_common_vfwprintf` |
| 118 | `ferror` |
| 82 | `_read` |
| 16 | `__stdio_common_vsscanf` |
| 119 | `fflush` |
| 122 | `fgets` |
| 107 | `_write` |
| 13 | `__stdio_common_vsprintf` |
| 70 | `_lseeki64` |
| 127 | `fputc` |
| 47 | `_fseeki64` |
| 23 | `_close` |
| 73 | `_open` |
| 17 | `__stdio_common_vswprintf` |
| 87 | `_setmode` |
| 66 | `_isatty` |
| 38 | `_fileno` |
| 3 | `__stdio_common_vfprintf` |
| 0 | `__acrt_iob_func` |
| 137 | `ftell` |
| 125 | `fopen` |
| 128 | `fputs` |
| 116 | `fclose` |
| 138 | `fwrite` |
| 135 | `fseek` |
| 131 | `fread` |

#### `api-ms-win-crt-string-l1-1-0.dll` (30 imports)

| hint | name / ordinal |
|---:|---|
| 139 | `strlen` |
| 138 | `strcspn` |
| 140 | `strncat` |
| 134 | `strcmp` |
| 52 | `_strnicmp` |
| 107 | `islower` |
| 108 | `isprint` |
| 151 | `tolower` |
| 163 | `wcslen` |
| 147 | `strspn` |
| 41 | `_strdup` |
| 101 | `isalpha` |
| 152 | `toupper` |
| 136 | `strcpy` |
| 142 | `strncmp` |
| 167 | `wcsncpy` |
| 42 | `_stricmp` |
| 110 | `isspace` |
| 143 | `strncpy` |
| 118 | `iswdigit` |
| 112 | `iswalnum` |
| 113 | `iswalpha` |
| 125 | `iswxdigit` |
| 145 | `strnlen` |
| 100 | `isalnum` |
| 123 | `iswspace` |
| 158 | `wcscmp` |
| 160 | `wcscpy` |
| 166 | `wcsncmp` |
| 146 | `strpbrk` |

#### `api-ms-win-crt-time-l1-1-0.dll` (10 imports)

| hint | name / ordinal |
|---:|---|
| 8 | `__daylight` |
| 35 | `_localtime64` |
| 31 | `_gmtime64` |
| 70 | `strftime` |
| 48 | `_time64` |
| 40 | `_mktime64` |
| 51 | `_tzset` |
| 10 | `__timezone` |
| 32 | `_gmtime64_s` |
| 69 | `clock` |

#### `api-ms-win-crt-utility-l1-1-0.dll` (3 imports)

| hint | name / ordinal |
|---:|---|
| 25 | `qsort` |
| 29 | `srand` |
| 27 | `rand` |

#### `bcrypt.dll` (1 imports)

| hint | name / ordinal |
|---:|---|
| 29 | `BCryptGenRandom` |

#### `ole32.dll` (6 imports)

| hint | name / ordinal |
|---:|---|
| 96 | `CoInitialize` |
| 145 | `CoUninitialize` |
| 466 | `PropVariantClear` |
| 42 | `CoCreateGuid` |
| 43 | `CoCreateInstance` |
| 140 | `CoTaskMemFree` |

### Delay-loaded imports

#### `DSOUND.dll` (5 delay imports)

- `ordinal_6` (ord 6)
- `ordinal_1` (ord 1)
- `ordinal_3` (ord 3)
- `ordinal_9` (ord 9)
- `ordinal_8` (ord 8)

#### `MFPlat.DLL` (8 delay imports)

- `MFStartup` (ord None)
- `MFCreateMemoryBuffer` (ord None)
- `MFShutdown` (ord None)
- `MFTEnumEx` (ord None)
- `MFCreateMediaType` (ord None)
- `MFCreateDXGIDeviceManager` (ord None)
- `MFCreateSample` (ord None)
- `MFCreateDXGISurfaceBuffer` (ord None)

#### `XAudio2_9Redist.dll` (1 delay imports)

- `ordinal_1` (ord 1)

#### `d3d11.dll` (1 delay imports)

- `D3D11CreateDevice` (ord None)

#### `d3d12.dll` (1 delay imports)

- `ordinal_101` (ord 101)

#### `dxgi.dll` (2 delay imports)

- `CreateDXGIFactory` (ord None)
- `CreateDXGIFactory1` (ord None)

## launcher

- Image base: `0x140000000`
- Entry point VA: `0x1402a37c0` (file offset `0x2a2dc0`)
- Machine: `0x8664` (x64)
- Characteristics: `0x22`
- DllCharacteristics: `0xc160`
- SizeOfCode: `0x2e3e00`
- Directories present: export=False, import=True, delay=False, tls=True, debug=True, load_config=True, resources=True

### Exports

_(none)_

### Imports

#### `ADVAPI32.dll` (13 imports)

| hint | name / ordinal |
|---:|---|
| 194 | `CryptAcquireContextW` |
| 196 | `CryptCreateHash` |
| 199 | `CryptDestroyHash` |
| 210 | `CryptGenRandom` |
| 213 | `CryptGetHashParam` |
| 217 | `CryptHashData` |
| 220 | `CryptReleaseContext` |
| 237 | `DeregisterEventSource` |
| 597 | `RegCloseKey` |
| 646 | `RegOpenKeyExW` |
| 659 | `RegQueryValueExW` |
| 680 | `RegisterEventSourceW` |
| 698 | `ReportEventW` |

#### `CRYPT32.dll` (16 imports)

| hint | name / ordinal |
|---:|---|
| 4 | `CertAddCertificateContextToStore` |
| 18 | `CertCloseStore` |
| 27 | `CertCreateCertificateChainEngine` |
| 44 | `CertEnumCertificatesInStore` |
| 53 | `CertFindCertificateInStore` |
| 55 | `CertFindExtension` |
| 61 | `CertFreeCertificateChain` |
| 62 | `CertFreeCertificateChainEngine` |
| 64 | `CertFreeCertificateContext` |
| 69 | `CertGetCertificateChain` |
| 75 | `CertGetNameStringW` |
| 89 | `CertOpenStore` |
| 91 | `CertOpenSystemStoreW` |
| 131 | `CryptDecodeObjectEx` |
| 197 | `CryptQueryObject` |
| 223 | `CryptStringToBinaryW` |

#### `GDI32.dll` (23 imports)

| hint | name / ordinal |
|---:|---|
| 19 | `BitBlt` |
| 25 | `ChoosePixelFormat` |
| 34 | `CombineRgn` |
| 41 | `CreateBitmap` |
| 48 | `CreateCompatibleBitmap` |
| 49 | `CreateCompatibleDC` |
| 52 | `CreateDCW` |
| 55 | `CreateDIBSection` |
| 67 | `CreateFontIndirectW` |
| 83 | `CreateRectRgn` |
| 402 | `DeleteDC` |
| 405 | `DeleteObject` |
| 406 | `DescribePixelFormat` |
| 657 | `GetDIBits` |
| 658 | `GetDeviceCaps` |
| 659 | `GetDeviceGammaRamp` |
| 717 | `GetPixelFormat` |
| 742 | `GetTextExtentPoint32A` |
| 751 | `GetTextMetricsW` |
| 892 | `SelectObject` |
| 911 | `SetDeviceGammaRamp` |
| 929 | `SetPixelFormat` |
| 956 | `SwapBuffers` |

#### `IMM32.dll` (9 imports)

| hint | name / ordinal |
|---:|---|
| 26 | `ImmAssociateContext` |
| 52 | `ImmGetCandidateListW` |
| 57 | `ImmGetCompositionStringW` |
| 59 | `ImmGetContext` |
| 72 | `ImmGetIMEFileNameA` |
| 100 | `ImmNotifyIME` |
| 107 | `ImmReleaseContext` |
| 118 | `ImmSetCompositionStringW` |
| 119 | `ImmSetCompositionWindow` |

#### `KERNEL32.dll` (177 imports)

| hint | name / ordinal |
|---:|---|
| 0 | `AcquireSRWLockExclusive` |
| 136 | `CancelIo` |
| 157 | `CloseHandle` |
| 176 | `CompareStringA` |
| 177 | `CompareStringEx` |
| 179 | `CompareStringW` |
| 212 | `CreateDirectoryW` |
| 214 | `CreateEventA` |
| 217 | `CreateEventW` |
| 222 | `CreateFileA` |
| 230 | `CreateFileW` |
| 258 | `CreateProcessW` |
| 262 | `CreateSemaphoreA` |
| 265 | `CreateSemaphoreW` |
| 271 | `CreateThread` |
| 280 | `CreateToolhelp32Snapshot` |
| 293 | `DebugBreak` |
| 296 | `DecodePointer` |
| 303 | `DeleteCriticalSection` |
| 307 | `DeleteFileA` |
| 310 | `DeleteFileW` |
| 321 | `DeviceIoControl` |
| 335 | `DuplicateHandle` |
| 339 | `EncodePointer` |
| 343 | `EnterCriticalSection` |
| 379 | `EnumSystemLocalesW` |
| 390 | `ExitProcess` |
| 391 | `ExitThread` |
| 402 | `FileTimeToSystemTime` |
| 413 | `FindClose` |
| 419 | `FindFirstFileExW` |
| 424 | `FindFirstFileW` |
| 436 | `FindNextFileW` |
| 450 | `FlsAlloc` |
| 451 | `FlsFree` |
| 452 | `FlsGetValue` |
| 454 | `FlsSetValue` |
| 456 | `FlushFileBuffers` |
| 463 | `FormatMessageA` |
| 464 | `FormatMessageW` |
| 467 | `FreeEnvironmentStringsW` |
| 468 | `FreeLibrary` |
| 469 | `FreeLibraryAndExitThread` |
| 475 | `GetACP` |
| 489 | `GetBinaryTypeW` |
| 490 | `GetCPInfo` |
| 511 | `GetCommandLineA` |
| 512 | `GetCommandLineW` |
| 549 | `GetConsoleMode` |
| 553 | `GetConsoleOutputCP` |
| 570 | `GetCurrentDirectoryW` |
| 577 | `GetCurrentProcess` |
| 578 | `GetCurrentProcessId` |
| 581 | `GetCurrentThread` |
| 582 | `GetCurrentThreadId` |
| 588 | `GetDateFormatW` |
| 602 | `GetDriveTypeW` |
| 610 | `GetEnvironmentStringsW` |
| 611 | `GetEnvironmentVariableA` |
| 612 | `GetEnvironmentVariableW` |
| 615 | `GetExitCodeProcess` |
| 621 | `GetFileAttributesExW` |
| 624 | `GetFileAttributesW` |
| 626 | `GetFileInformationByHandle` |
| 632 | `GetFileSizeEx` |
| 633 | `GetFileTime` |
| 634 | `GetFileType` |
| 645 | `GetFullPathNameW` |
| 653 | `GetLastError` |
| 655 | `GetLocaleInfoA` |
| 657 | `GetLocaleInfoW` |
| 673 | `GetModuleFileNameW` |
| 674 | `GetModuleHandleA` |
| 676 | `GetModuleHandleExW` |
| 677 | `GetModuleHandleW` |
| 710 | `GetOEMCP` |
| 711 | `GetOverlappedResult` |
| 733 | `GetProcAddress` |
| 740 | `GetProcessHeap` |
| 769 | `GetStartupInfoW` |
| 771 | `GetStdHandle` |
| 776 | `GetStringTypeW` |
| 785 | `GetSystemDirectoryW` |
| 788 | `GetSystemInfo` |
| 792 | `GetSystemTime` |
| 794 | `GetSystemTimeAsFileTime` |
| 828 | `GetTickCount` |
| 833 | `GetTimeFormatW` |
| 835 | `GetTimeZoneInformation` |
| 841 | `GetUserDefaultLCID` |
| 868 | `GlobalAlloc` |
| 875 | `GlobalFree` |
| 879 | `GlobalLock` |
| 881 | `GlobalMemoryStatusEx` |
| 886 | `GlobalUnlock` |
| 892 | `HeapAlloc` |
| 896 | `HeapFree` |
| 899 | `HeapReAlloc` |
| 901 | `HeapSize` |
| 917 | `InitializeCriticalSection` |
| 918 | `InitializeCriticalSectionAndSpinCount` |
| 919 | `InitializeCriticalSectionEx` |
| 922 | `InitializeSListHead` |
| 944 | `IsDebuggerPresent` |
| 952 | `IsProcessorFeaturePresent` |
| 958 | `IsValidCodePage` |
| 960 | `IsValidLocale` |
| 965 | `IsWow64Process2` |
| 995 | `LCMapStringEx` |
| 996 | `LCMapStringW` |
| 1008 | `LeaveCriticalSection` |
| 1012 | `LoadLibraryA` |
| 1014 | `LoadLibraryExW` |
| 1015 | `LoadLibraryW` |
| 1026 | `LocalFree` |
| 1051 | `MoveFileExA` |
| 1055 | `MoveFileW` |
| 1058 | `MulDiv` |
| 1059 | `MultiByteToWideChar` |
| 1087 | `OpenProcess` |
| 1099 | `OutputDebugStringW` |
| 1108 | `PeekNamedPipe` |
| 1118 | `Process32First` |
| 1120 | `Process32Next` |
| 1153 | `QueryPerformanceCounter` |
| 1154 | `QueryPerformanceFrequency` |
| 1176 | `RaiseException` |
| 1190 | `ReadConsoleW` |
| 1193 | `ReadFile` |
| 1258 | `ReleaseSRWLockExclusive` |
| 1260 | `ReleaseSemaphore` |
| 1280 | `ResetEvent` |
| 1289 | `RtlCaptureContext` |
| 1297 | `RtlLookupFunctionEntry` |
| 1299 | `RtlPcToFileHeader` |
| 1302 | `RtlUnwind` |
| 1303 | `RtlUnwindEx` |
| 1304 | `RtlVirtualUnwind` |
| 1327 | `SetConsoleCtrlHandler` |
| 1366 | `SetEndOfFile` |
| 1369 | `SetEnvironmentVariableA` |
| 1370 | `SetEnvironmentVariableW` |
| 1371 | `SetErrorMode` |
| 1372 | `SetEvent` |
| 1384 | `SetFilePointer` |
| 1385 | `SetFilePointerEx` |
| 1400 | `SetLastError` |
| 1427 | `SetStdHandle` |
| 1440 | `SetThreadExecutionState` |
| 1447 | `SetThreadPriority` |
| 1464 | `SetUnhandledExceptionFilter` |
| 1480 | `Sleep` |
| 1482 | `SleepConditionVariableSRW` |
| 1483 | `SleepEx` |
| 1492 | `SystemTimeToFileTime` |
| 1493 | `SystemTimeToTzSpecificLocalTime` |
| 1496 | `TerminateProcess` |
| 1514 | `TlsAlloc` |
| 1515 | `TlsFree` |
| 1516 | `TlsGetValue` |
| 1518 | `TlsSetValue` |
| 1522 | `TryAcquireSRWLockExclusive` |
| 1524 | `TryEnterCriticalSection` |
| 1531 | `UnhandledExceptionFilter` |
| 1551 | `VerSetConditionMask` |
| 1555 | `VerifyVersionInfoW` |
| 1556 | `VirtualAlloc` |
| 1559 | `VirtualFree` |
| 1562 | `VirtualProtect` |
| 1573 | `WaitForSingleObject` |
| 1574 | `WaitForSingleObjectEx` |
| 1581 | `WakeAllConditionVariable` |
| 1612 | `WideCharToMultiByte` |
| 1631 | `WriteConsoleW` |
| 1632 | `WriteFile` |
| 1665 | `lstrcmpA` |
| 1677 | `lstrlenA` |

#### `OLEAUT32.dll` (1 imports)

| hint | name / ordinal |
|---:|---|
| None | `SysFreeString  (ord 6)` |

#### `SETUPAPI.dll` (6 imports)

| hint | name / ordinal |
|---:|---|
| 317 | `SetupDiDestroyDeviceInfoList` |
| 320 | `SetupDiEnumDeviceInfo` |
| 321 | `SetupDiEnumDeviceInterfaces` |
| 337 | `SetupDiGetClassDevsA` |
| 363 | `SetupDiGetDeviceInterfaceDetailA` |
| 369 | `SetupDiGetDeviceRegistryPropertyA` |

#### `SHELL32.dll` (7 imports)

| hint | name / ordinal |
|---:|---|
| 9 | `CommandLineToArgvW` |
| 37 | `DragAcceptFiles` |
| 38 | `DragFinish` |
| 42 | `DragQueryFileW` |
| 53 | `ExtractIconExW` |
| 336 | `SHGetFolderPathW` |
| 432 | `ShellExecuteW` |

#### `USER32.dll` (112 imports)

| hint | name / ordinal |
|---:|---|
| 4 | `AdjustWindowRectEx` |
| 8 | `AllowSetForegroundWindow` |
| 32 | `CallNextHookEx` |
| 34 | `CallWindowProcW` |
| 41 | `ChangeDisplaySettingsExW` |
| 78 | `ClientToScreen` |
| 79 | `ClipCursor` |
| 80 | `CloseClipboard` |
| 111 | `CreateIconFromResource` |
| 113 | `CreateIconIndirect` |
| 121 | `CreateWindowExA` |
| 122 | `CreateWindowExW` |
| 171 | `DefWindowProcW` |
| 181 | `DestroyIcon` |
| 185 | `DestroyWindow` |
| 188 | `DialogBoxIndirectParamW` |
| 193 | `DispatchMessageW` |
| 226 | `DrawTextW` |
| 237 | `EmptyClipboard` |
| 248 | `EndDialog` |
| 260 | `EnumDisplayDevicesW` |
| 261 | `EnumDisplayMonitors` |
| 265 | `EnumDisplaySettingsW` |
| 273 | `EnumWindows` |
| 285 | `FlashWindowEx` |
| 296 | `GetAsyncKeyState` |
| 305 | `GetClassInfoExW` |
| 314 | `GetClientRect` |
| 315 | `GetClipCursor` |
| 317 | `GetClipboardData` |
| 322 | `GetClipboardSequenceNumber` |
| 330 | `GetCursorPos` |
| 331 | `GetDC` |
| 335 | `GetDesktopWindow` |
| 342 | `GetDlgItem` |
| 346 | `GetDoubleClickTime` |
| 353 | `GetFocus` |
| 370 | `GetKeyState` |
| 371 | `GetKeyboardLayout` |
| 375 | `GetKeyboardState` |
| 385 | `GetMenu` |
| 400 | `GetMessageExtraInfo` |
| 403 | `GetMessageW` |
| 405 | `GetMonitorInfoW` |
| 410 | `GetParent` |
| 444 | `GetProcessWindowStation` |
| 447 | `GetPropW` |
| 450 | `GetRawInputData` |
| 451 | `GetRawInputDeviceInfoA` |
| 453 | `GetRawInputDeviceList` |
| 469 | `GetSystemMetrics` |
| 482 | `GetUpdateRect` |
| 486 | `GetUserObjectInformationW` |
| 502 | `GetWindowLongPtrW` |
| 503 | `GetWindowLongW` |
| 510 | `GetWindowRect` |
| 516 | `GetWindowTextLengthW` |
| 517 | `GetWindowTextW` |
| 518 | `GetWindowThreadProcessId` |
| 560 | `InvalidateRect` |
| 572 | `IsClipboardFormatAvailable` |
| 579 | `IsIconic` |
| 587 | `IsRectEmpty` |
| 604 | `IsWindowVisible` |
| 607 | `KillTimer` |
| 615 | `LoadCursorW` |
| 617 | `LoadIconW` |
| 619 | `LoadImageW` |
| 651 | `MapVirtualKeyW` |
| 658 | `MessageBoxA` |
| 665 | `MessageBoxW` |
| 682 | `OpenClipboard` |
| 696 | `PeekMessageW` |
| 700 | `PostMessageW` |
| 703 | `PostThreadMessageW` |
| 710 | `PtInRect` |
| 749 | `RegisterClassExA` |
| 750 | `RegisterClassExW` |
| 751 | `RegisterClassW` |
| 757 | `RegisterDeviceNotificationW` |
| 770 | `RegisterRawInputDevices` |
| 782 | `RegisterWindowMessageA` |
| 785 | `ReleaseDC` |
| 791 | `RemovePropW` |
| 798 | `ScreenToClient` |
| 813 | `SendMessageW` |
| 826 | `SetClipboardData` |
| 831 | `SetCursor` |
| 833 | `SetCursorPos` |
| 846 | `SetFocus` |
| 848 | `SetForegroundWindow` |
| 854 | `SetLayeredWindowAttributes` |
| 883 | `SetPropW` |
| 902 | `SetTimer` |
| 916 | `SetWindowLongPtrW` |
| 917 | `SetWindowLongW` |
| 920 | `SetWindowPos` |
| 921 | `SetWindowRgn` |
| 925 | `SetWindowTextW` |
| 930 | `SetWindowsHookExW` |
| 945 | `ShowWindow` |
| 960 | `SystemParametersInfoA` |
| 962 | `SystemParametersInfoW` |
| 969 | `ToUnicode` |
| 971 | `TrackMouseEvent` |
| 978 | `TranslateMessage` |
| 983 | `UnhookWindowsHookEx` |
| 988 | `UnregisterClassA` |
| 989 | `UnregisterClassW` |
| 990 | `UnregisterDeviceNotification` |
| 1015 | `ValidateRect` |
| 1032 | `WindowFromPoint` |

#### `VERSION.dll` (3 imports)

| hint | name / ordinal |
|---:|---|
| 0 | `GetFileVersionInfoA` |
| 4 | `GetFileVersionInfoSizeA` |
| 15 | `VerQueryValueA` |

#### `WINMM.dll` (21 imports)

| hint | name / ordinal |
|---:|---|
| 134 | `timeBeginPeriod` |
| 135 | `timeEndPeriod` |
| 138 | `timeGetTime` |
| 141 | `waveInAddBuffer` |
| 142 | `waveInClose` |
| 144 | `waveInGetDevCapsW` |
| 148 | `waveInGetNumDevs` |
| 151 | `waveInOpen` |
| 152 | `waveInPrepareHeader` |
| 153 | `waveInReset` |
| 154 | `waveInStart` |
| 156 | `waveInUnprepareHeader` |
| 158 | `waveOutClose` |
| 160 | `waveOutGetDevCapsW` |
| 162 | `waveOutGetErrorTextW` |
| 164 | `waveOutGetNumDevs` |
| 170 | `waveOutOpen` |
| 172 | `waveOutPrepareHeader` |
| 173 | `waveOutReset` |
| 178 | `waveOutUnprepareHeader` |
| 179 | `waveOutWrite` |

#### `WS2_32.dll` (25 imports)

| hint | name / ordinal |
|---:|---|
| None | `WSACleanup  (ord 116)` |
| None | `WSAGetLastError  (ord 111)` |
| 59 | `WSAIoctl` |
| None | `WSASetLastError  (ord 112)` |
| None | `WSAStartup  (ord 115)` |
| None | `__WSAFDIsSet  (ord 151)` |
| None | `accept  (ord 1)` |
| None | `bind  (ord 2)` |
| None | `closesocket  (ord 3)` |
| None | `connect  (ord 4)` |
| 165 | `freeaddrinfo` |
| 166 | `getaddrinfo` |
| None | `getpeername  (ord 5)` |
| None | `getsockname  (ord 6)` |
| None | `getsockopt  (ord 7)` |
| None | `htonl  (ord 8)` |
| None | `htons  (ord 9)` |
| None | `ioctlsocket  (ord 10)` |
| None | `listen  (ord 13)` |
| None | `ntohs  (ord 15)` |
| None | `recv  (ord 16)` |
| None | `select  (ord 18)` |
| None | `send  (ord 19)` |
| None | `setsockopt  (ord 21)` |
| None | `socket  (ord 23)` |

#### `bcrypt.dll` (1 imports)

| hint | name / ordinal |
|---:|---|
| 31 | `BCryptGenRandom` |

#### `ole32.dll` (5 imports)

| hint | name / ordinal |
|---:|---|
| 43 | `CoCreateInstance` |
| 97 | `CoInitializeEx` |
| 140 | `CoTaskMemFree` |
| 145 | `CoUninitialize` |
| 466 | `PropVariantClear` |

## svc

- Image base: `0x400000`
- Entry point VA: `0x483840` (file offset `0x82c40`)
- Machine: `0x14c` (x86)
- Characteristics: `0x102`
- DllCharacteristics: `0xc140`
- SizeOfCode: `0xaf000`
- Directories present: export=False, import=True, delay=False, tls=True, debug=True, load_config=True, resources=True

### Exports

_(none)_

### Imports

#### `ADVAPI32.dll` (39 imports)

| hint | name / ordinal |
|---:|---|
| 74 | `BuildExplicitAccessWithNameW` |
| 91 | `ChangeServiceConfig2W` |
| 101 | `CloseServiceHandle` |
| 106 | `ControlService` |
| 129 | `ConvertStringSecurityDescriptorToSecurityDescriptorW` |
| 131 | `ConvertStringSidToSidW` |
| 145 | `CreateServiceW` |
| 194 | `CryptAcquireContextW` |
| 196 | `CryptCreateHash` |
| 199 | `CryptDestroyHash` |
| 210 | `CryptGenRandom` |
| 213 | `CryptGetHashParam` |
| 217 | `CryptHashData` |
| 220 | `CryptReleaseContext` |
| 236 | `DeleteService` |
| 328 | `GetSecurityDescriptorDacl` |
| 347 | `GetTokenInformation` |
| 378 | `InitializeSecurityDescriptor` |
| 404 | `LookupAccountSidW` |
| 527 | `OpenProcessToken` |
| 529 | `OpenSCManagerW` |
| 531 | `OpenServiceW` |
| 585 | `QueryServiceObjectSecurity` |
| 586 | `QueryServiceStatus` |
| 597 | `RegCloseKey` |
| 606 | `RegCreateKeyExW` |
| 617 | `RegDeleteKeyW` |
| 621 | `RegDeleteValueW` |
| 635 | `RegGetValueW` |
| 646 | `RegOpenKeyExW` |
| 659 | `RegQueryValueExW` |
| 675 | `RegSetValueExW` |
| 684 | `RegisterServiceCtrlHandlerExW` |
| 722 | `SetEntriesInAclW` |
| 738 | `SetSecurityDescriptorDacl` |
| 747 | `SetServiceObjectSecurity` |
| 748 | `SetServiceStatus` |
| 756 | `StartServiceCtrlDispatcherW` |
| 757 | `StartServiceW` |

#### `CRYPT32.dll` (15 imports)

| hint | name / ordinal |
|---:|---|
| 4 | `CertAddCertificateContextToStore` |
| 18 | `CertCloseStore` |
| 27 | `CertCreateCertificateChainEngine` |
| 44 | `CertEnumCertificatesInStore` |
| 53 | `CertFindCertificateInStore` |
| 55 | `CertFindExtension` |
| 61 | `CertFreeCertificateChain` |
| 62 | `CertFreeCertificateChainEngine` |
| 64 | `CertFreeCertificateContext` |
| 69 | `CertGetCertificateChain` |
| 75 | `CertGetNameStringW` |
| 89 | `CertOpenStore` |
| 133 | `CryptDecodeObjectEx` |
| 200 | `CryptQueryObject` |
| 228 | `CryptStringToBinaryW` |

#### `KERNEL32.dll` (149 imports)

| hint | name / ordinal |
|---:|---|
| 0 | `AcquireSRWLockExclusive` |
| 157 | `CloseHandle` |
| 177 | `CompareStringEx` |
| 179 | `CompareStringW` |
| 212 | `CreateDirectoryW` |
| 217 | `CreateEventW` |
| 227 | `CreateFileMappingW` |
| 230 | `CreateFileW` |
| 272 | `CreateThread` |
| 295 | `DecodePointer` |
| 302 | `DeleteCriticalSection` |
| 309 | `DeleteFileW` |
| 331 | `DuplicateHandle` |
| 335 | `EncodePointer` |
| 339 | `EnterCriticalSection` |
| 374 | `EnumSystemLocalesW` |
| 384 | `ExitProcess` |
| 385 | `ExitThread` |
| 388 | `ExpandEnvironmentStringsW` |
| 396 | `FileTimeToSystemTime` |
| 407 | `FindClose` |
| 413 | `FindFirstFileExW` |
| 418 | `FindFirstFileW` |
| 430 | `FindNextFileW` |
| 444 | `FlsAlloc` |
| 445 | `FlsFree` |
| 446 | `FlsGetValue` |
| 448 | `FlsSetValue` |
| 450 | `FlushFileBuffers` |
| 457 | `FormatMessageA` |
| 461 | `FreeEnvironmentStringsW` |
| 462 | `FreeLibrary` |
| 463 | `FreeLibraryAndExitThread` |
| 469 | `GetACP` |
| 484 | `GetCPInfo` |
| 505 | `GetCommandLineA` |
| 506 | `GetCommandLineW` |
| 543 | `GetConsoleMode` |
| 547 | `GetConsoleOutputCP` |
| 564 | `GetCurrentDirectoryW` |
| 571 | `GetCurrentProcess` |
| 572 | `GetCurrentProcessId` |
| 576 | `GetCurrentThreadId` |
| 581 | `GetDateFormatW` |
| 595 | `GetDriveTypeW` |
| 603 | `GetEnvironmentStringsW` |
| 604 | `GetEnvironmentVariableA` |
| 608 | `GetExitCodeProcess` |
| 614 | `GetFileAttributesExW` |
| 617 | `GetFileAttributesW` |
| 619 | `GetFileInformationByHandle` |
| 625 | `GetFileSizeEx` |
| 626 | `GetFileTime` |
| 627 | `GetFileType` |
| 638 | `GetFullPathNameW` |
| 647 | `GetLastError` |
| 650 | `GetLocaleInfoEx` |
| 651 | `GetLocaleInfoW` |
| 667 | `GetModuleFileNameW` |
| 668 | `GetModuleHandleA` |
| 670 | `GetModuleHandleExW` |
| 671 | `GetModuleHandleW` |
| 703 | `GetOEMCP` |
| 726 | `GetProcAddress` |
| 733 | `GetProcessHeap` |
| 762 | `GetStartupInfoW` |
| 764 | `GetStdHandle` |
| 769 | `GetStringTypeW` |
| 778 | `GetSystemDirectoryW` |
| 785 | `GetSystemTime` |
| 787 | `GetSystemTimeAsFileTime` |
| 802 | `GetTempPathW` |
| 821 | `GetTickCount` |
| 826 | `GetTimeFormatW` |
| 828 | `GetTimeZoneInformation` |
| 832 | `GetUserDefaultLCID` |
| 866 | `GlobalFree` |
| 883 | `HeapAlloc` |
| 887 | `HeapFree` |
| 890 | `HeapReAlloc` |
| 892 | `HeapSize` |
| 908 | `InitializeCriticalSection` |
| 909 | `InitializeCriticalSectionAndSpinCount` |
| 910 | `InitializeCriticalSectionEx` |
| 913 | `InitializeSListHead` |
| 941 | `IsDebuggerPresent` |
| 949 | `IsProcessorFeaturePresent` |
| 955 | `IsValidCodePage` |
| 957 | `IsValidLocale` |
| 962 | `IsWow64Process2` |
| 961 | `IsWow64Process` |
| 969 | `K32EnumProcesses` |
| 979 | `K32GetModuleFileNameExW` |
| 983 | `K32GetProcessImageFileNameW` |
| 992 | `LCMapStringEx` |
| 993 | `LCMapStringW` |
| 1005 | `LeaveCriticalSection` |
| 1009 | `LoadLibraryA` |
| 1011 | `LoadLibraryExW` |
| 1012 | `LoadLibraryW` |
| 1018 | `LocalAlloc` |
| 1023 | `LocalFree` |
| 1039 | `MapViewOfFile` |
| 1048 | `MoveFileExA` |
| 1049 | `MoveFileExW` |
| 1052 | `MoveFileW` |
| 1056 | `MultiByteToWideChar` |
| 1084 | `OpenProcess` |
| 1105 | `PeekNamedPipe` |
| 1141 | `QueryDosDeviceW` |
| 1150 | `QueryPerformanceCounter` |
| 1151 | `QueryPerformanceFrequency` |
| 1172 | `RaiseException` |
| 1186 | `ReadConsoleW` |
| 1189 | `ReadFile` |
| 1254 | `ReleaseSRWLockExclusive` |
| 1263 | `RemoveDirectoryW` |
| 1276 | `ResetEvent` |
| 1289 | `RtlUnwind` |
| 1350 | `SetEndOfFile` |
| 1354 | `SetEnvironmentVariableW` |
| 1356 | `SetEvent` |
| 1363 | `SetFileAttributesW` |
| 1369 | `SetFilePointerEx` |
| 1385 | `SetLastError` |
| 1412 | `SetStdHandle` |
| 1448 | `SetUnhandledExceptionFilter` |
| 1464 | `Sleep` |
| 1466 | `SleepConditionVariableSRW` |
| 1467 | `SleepEx` |
| 1477 | `SystemTimeToTzSpecificLocalTime` |
| 1480 | `TerminateProcess` |
| 1481 | `TerminateThread` |
| 1498 | `TlsAlloc` |
| 1499 | `TlsFree` |
| 1500 | `TlsGetValue` |
| 1502 | `TlsSetValue` |
| 1514 | `UnhandledExceptionFilter` |
| 1517 | `UnmapViewOfFile` |
| 1534 | `VerSetConditionMask` |
| 1538 | `VerifyVersionInfoW` |
| 1545 | `VirtualProtect` |
| 1554 | `WaitForMultipleObjects` |
| 1556 | `WaitForSingleObject` |
| 1557 | `WaitForSingleObjectEx` |
| 1564 | `WakeAllConditionVariable` |
| 1595 | `WideCharToMultiByte` |
| 1614 | `WriteConsoleW` |
| 1615 | `WriteFile` |

#### `SHELL32.dll` (4 imports)

| hint | name / ordinal |
|---:|---|
| 313 | `SHFileOperationW` |
| 336 | `SHGetFolderPathW` |
| 346 | `SHGetKnownFolderPath` |
| 431 | `ShellExecuteExW` |

#### `VERSION.dll` (3 imports)

| hint | name / ordinal |
|---:|---|
| 7 | `GetFileVersionInfoSizeW` |
| 8 | `GetFileVersionInfoW` |
| 16 | `VerQueryValueW` |

#### `WS2_32.dll` (25 imports)

| hint | name / ordinal |
|---:|---|
| None | `WSACleanup  (ord 116)` |
| None | `WSAGetLastError  (ord 111)` |
| 59 | `WSAIoctl` |
| None | `WSASetLastError  (ord 112)` |
| None | `WSAStartup  (ord 115)` |
| None | `__WSAFDIsSet  (ord 151)` |
| None | `accept  (ord 1)` |
| None | `bind  (ord 2)` |
| None | `closesocket  (ord 3)` |
| None | `connect  (ord 4)` |
| 150 | `freeaddrinfo` |
| 151 | `getaddrinfo` |
| None | `getpeername  (ord 5)` |
| None | `getsockname  (ord 6)` |
| None | `getsockopt  (ord 7)` |
| None | `htonl  (ord 8)` |
| None | `htons  (ord 9)` |
| None | `ioctlsocket  (ord 10)` |
| None | `listen  (ord 13)` |
| None | `ntohs  (ord 15)` |
| None | `recv  (ord 16)` |
| None | `select  (ord 18)` |
| None | `send  (ord 19)` |
| None | `setsockopt  (ord 21)` |
| None | `socket  (ord 23)` |

#### `ncrypt.dll` (4 imports)

| hint | name / ordinal |
|---:|---|
| 78 | `NCryptExportKey` |
| 81 | `NCryptFreeObject` |
| 84 | `NCryptImportKey` |
| 91 | `NCryptOpenStorageProvider` |

#### `ole32.dll` (1 imports)

| hint | name / ordinal |
|---:|---|
| 137 | `CoTaskMemFree` |

#### `tbs.dll` (5 imports)

| hint | name / ordinal |
|---:|---|
| 3 | `Tbsi_Context_Create` |
| 7 | `Tbsi_GetDeviceInfo` |
| 17 | `Tbsip_Cancel_Commands` |
| 18 | `Tbsip_Context_Close` |
| 19 | `Tbsip_Submit_Command` |

