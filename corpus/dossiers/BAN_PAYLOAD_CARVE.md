# BAN_PAYLOAD_CARVE

**Status:** corrected against the pinned client SDK on 2026-12-05. This file covers
byte-verified export wrappers and the public action contract. It does not recover
Epic's server-side ban logic.

## 1. Binary identity

| Copy | Size | SHA-256 |
|---|---:|---|
| Pinned `binaries/EOSSDK-Win64-Shipping.dll` | 47,839,632 | `7C3310271C39C19B140554F7263813853CE3C116636F7CB1C85BA35C056811E2` |
| Current installed copy, audited separately | 47,891,344 | `35D960292E1C4D379D744913EF19169ACA3BF479683FB104CFCD270079635B60` |

The pinned image base is `0x180000000`; it has 57 export names containing
`AntiCheat`. The installed copy has drifted, so pinned VAs must not be applied to
it without re-resolution.

## 2. Byte-verified wrappers

Each selected export reaches an interface method through an indirect vtable call.
These addresses and slots were independently re-read from the pinned image:

| Export | VA | Vtable byte offset |
|---|---:|---:|
| `EOS_AntiCheatClient_AddNotifyPeerActionRequired` | `0x180E74DA0` | `0x20` |
| `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` | `0x180E74F40` | `0x40` |
| `EOS_AntiCheatServer_AddNotifyClientActionRequired` | `0x180E75880` | `0x10` |
| `EOS_AntiCheatServer_UnprotectMessage` | `0x180E75E80` | `0x80` |

The complete pinned export catalog remains in `47_eossdk_full_export_walk.md`.
The server interface is used by a game server; the client interface's similarly
named peer callback concerns a remote peer. Neither export's presence proves that
Fortnite's local kick passed through that callback.

### `EOS_AntiCheatServer_UnprotectMessage` head

```asm
0x180E75E80  sub rsp, 0x28
0x180E75E84  test rcx, rcx
0x180E75E87  je   0x180E75EA9
0x180E75E89  test rdx, rdx
0x180E75E8C  je   0x180E75EA9
0x180E75E8E  test r8, r8
0x180E75E91  je   0x180E75EA9
0x180E75E93  test r9, r9
0x180E75E96  je   0x180E75EA9
0x180E75E98  mov  rcx, qword ptr [rcx]
0x180E75E9B  mov  rax, qword ptr [rcx]
0x180E75E9E  call qword ptr [rax + 0x80]
0x180E75EA4  add  rsp, 0x28
0x180E75EA8  ret
0x180E75EA9  cmp  byte ptr [rip + 0x1E9AA90], 2
0x180E75EB0  jb   0x180E75EB7
0x180E75EB2  call 0x180E75ED0
0x180E75EB7  mov  eax, 0xA
0x180E75EBC  add  rsp, 0x28
0x180E75EC0  ret
```

The wrapper has zero direct `call rel32` callers in the pinned DLL. That is a
bounded caller search, not evidence about callers in Fortnite or a dedicated
server.

## 3. Literal-search negative

The following probes have zero occurrences in **both** the pinned and current
installed copies:

- `[AntiCheatServer] [ClientActionRequired]`
- `ClientActionRequired Client:%p Action:%i ActionReason:%i Details:%s`
- `ApplyLocalTemporaryBan`
- `TemporaryBan`
- `QueuePeerKick`

This disproves only the presence of those exact byte strings in these two images.
It does not prove direct callback marshalling, absence of a cooldown cache, or
that the host alone determines ban duration. The contradictory addresses in
`EOSSDK_ANTICHEAT_COMMON_TYPES.md` have no matching binary hash and do not match
either audited image; they are not current-build evidence.

## 4. Public action contract — not byte-carved

Epic's official API reference defines `EOS_EAntiCheatCommonClientAction` as:

| Value | Name | Contract meaning |
|---:|---|---|
| 0 | `EOS_ACCCA_Invalid` | Not used |
| 1 | `EOS_ACCCA_RemovePlayer` | Remove the client/peer from the current game session |

`EOS_EAntiCheatCommonClientActionReason` is:

| Value | Name |
|---:|---|
| 0 | `EOS_ACCCAR_Invalid` |
| 1 | `EOS_ACCCAR_InternalError` |
| 2 | `EOS_ACCCAR_InvalidMessage` |
| 3 | `EOS_ACCCAR_AuthenticationFailed` |
| 4 | `EOS_ACCCAR_NullClient` |
| 5 | `EOS_ACCCAR_HeartbeatTimeout` |
| 6 | `EOS_ACCCAR_ClientViolation` |
| 7 | `EOS_ACCCAR_BackendViolation` |
| 8 | `EOS_ACCCAR_TemporaryCooldown` |
| 9 | `EOS_ACCCAR_TemporaryBanned` |
| 10 | `EOS_ACCCAR_PermanentBanned` |

Sources: Epic's official [action enum](https://dev.epicgames.com/docs/api-ref/enums/eos-e-anti-cheat-common-client-action)
and [reason enum](https://dev.epicgames.com/docs/api-ref/enums/eos-e-anti-cheat-common-client-action-reason).
The integer values and names are public-contract facts, not enum strings carved
from the release DLL.

## 5. Callback data contract

Epic's official
[`EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo`](https://dev.epicgames.com/docs/api-ref/structs/eos-anti-cheat-common-on-client-action-required-callback-info)
lists these fields in order:

```cpp
void* ClientData;
EOS_AntiCheatCommon_ClientHandle ClientHandle;
EOS_EAntiCheatCommonClientAction ClientAction;
EOS_EAntiCheatCommonClientActionReason ActionReasonCode;
const char* ActionReasonDetailsString;
```

On x64 Windows the ordinary C layout is **[ABI-derived, not runtime-captured]**:
`+0x00 ClientData`, `+0x08 ClientHandle`, `+0x10 ClientAction`,
`+0x14 ActionReasonCode`, `+0x18 ActionReasonDetailsString`, size `0x20`.
The field is `ClientHandle`, not the older dossier's `Client`.

The callback contract does not assign an exact duration to any reason. Fortnite's
account, matchmaking, hardware-scope, and duration decisions remain outside this
client DLL evidence.

## 6. Message-path correction

Epic documents
[`EOS_AntiCheatServer_ReceiveMessageFromClient`](https://dev.epicgames.com/docs/api-ref/functions/eos-anti-cheat-server-receive-message-from-client)
as the entry for anti-cheat messages from a client during an active session.
It separately documents
[`EOS_AntiCheatServer_UnprotectMessage`](https://dev.epicgames.com/docs/api-ref/functions/eos-anti-cheat-server-unprotect-message)
as **optional NetProtect game-message decryption**, with authentication-tag,
replay/ordering, and session-key error results.

Therefore the earlier claims that every action/ban message must traverse
`UnprotectMessage`, that its envelope is specifically HMAC-based, or that the
wrapper alone proves there is no client-side spoof surface are retracted. The
cryptographic algorithm and backend assertion path are not recovered by this
wrapper audit.

## 7. Reproduction

```powershell
cd C:\Users\user\Downloads\eac
python extract/audit_ban_kick.py --live-eossdk "C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll"
```

The command validates the pinned hash, size, export count, four wrapper VA/slot
pairs, literal negatives, and sanitized kick corpus. Machine output:
`extract/ban_kick_audit.json`. The older `extract/eossdk_ban_carve.py` generated
superseded inference-heavy prose and is not the authoritative reproducer.
