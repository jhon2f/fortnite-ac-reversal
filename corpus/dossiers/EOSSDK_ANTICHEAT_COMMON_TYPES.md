# EOSSDK AntiCheatCommon Types - Byte-Level Discovery

- source DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- image_base: `0x180000000`
- total strings scanned: 34504

## Summary counts

- Action-enum cmp (imm=1) sites near `[ClientActionRequired]` xref: **70**
- ActionReason-enum cmp (imm=9/10/11) sites near anchor: **1**
- Standalone enum-value name strings (Invalid/HeartbeatTimeout/...): **3**
- Struct initializers (shape match): **2**
- 'AntiCheatCommon' mangled/string hits: **10**
- 'Common' vtable-name candidates: **0**

## `AntiCheatCommon` string table hits

| VA | pattern | text |
|---|---|---|
| 0x181bbe300 | AntiCheatCommon | `Invalid parameter EOS_AntiCheatCommon_RegisterEventOptions.EventId reason: must be >= EOS_ANTICHEATCOMMON_REGISTEREVENT_CUSTOMEVENTBASE` |
| 0x181bbe410 | AntiCheatCommon | `Invalid parameter EOS_AntiCheatCommon_RegisterEventOptions.EventName reason: must not be empty or null` |
| 0x181bbe4e0 | AntiCheatCommon | `Invalid parameter EOS_AntiCheatCommon_RegisterEventOptions.EventName reason: must contain only characters 0-9, A-Z, a-z, '_', '-'` |
| 0x181bbe5f0 | AntiCheatCommon | `Invalid parameter range EOS_AntiCheatCommon_RegisterEventOptions.ParamDefsCount (%d), expected (%d) to (%d) ` |
| 0x181bbe6d0 | AntiCheatCommon | `Invalid parameter EOS_AntiCheatCommon_RegisterEventOptions.ParamDefs[i].ParamName reason: must not be empty or null` |
| 0x181bbe7c0 | AntiCheatCommon | `Invalid parameter EOS_AntiCheatCommon_RegisterEventOptions.ParamDefs[i].ParamName reason: must contain only characters 0-9, A-Z, a-z, '_', '-'` |
| 0x181bbe8e0 | AntiCheatCommon | `Invalid parameter EOS_AntiCheatCommon_RegisterEventOptions.ParamDefs[i].ParamType reason: must not be EOS_ACCEPT_Invalid` |
| 0x181bbeb80 | AntiCheatCommon | `Invalid parameter EOS_AntiCheatCommon_LogEventOptions.Params reason: must not be null` |
| 0x181bbec30 | AntiCheatCommon | `Invalid parameter EOS_AntiCheatCommon_LogEventOptions.ParamsCount reason: must be > 0` |
| 0x181bc6410 | AntiCheatCommon | `Invalid parameter EOS_AntiCheatCommon_SetClientDetailsOptions.ClientHandle reason: cannot be zero` |

## `Common` vtable/class name candidates

(none; MSVC Shipping RTTI stripped in this build)

## Standalone enum-value name strings

| VA | name |
|---|---|
| 0x181be80d0 | `Invalid` |
| 0x181bed040 | `HeartbeatTimeout` |
| 0x181bed068 | `InternalError` |

## `[ClientActionRequired]` format-string anchors

- 0x181bc81a0: `[AntiCheatServer] [ClientActionRequired] Deferring client action due to service or backend status. Client: %p Action: %i ActionReason: %i Details: %s`
- 0x181bc82d0: `[AntiCheatServer] [ClientActionRequired] Client: %p Action: %i ActionReason: %i Details: %s`
- 0x181bc8690: `[AntiCheatServer] [ClientActionRequired] Delivering previously deferred action. Client: %p Action: %i ActionReason: %i Details: %s`

### Code xrefs to those format strings

- code 0x180a58c39 -> str 0x181bc81a0
- code 0x180a58c99 -> str 0x181bc82d0
- code 0x180a5abc9 -> str 0x181bc8690

## Action-enum cmp bound sites (imm=1 within ±0x1000 of anchor)

| VA | insn | anchor xref |
|---|---|---|
| 0x180a57c43 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a57c5d | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a57e5a | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a57e6f | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a57eb6 | `cmp r14d, 0x1` | 0x180a58c39 |
| 0x180a581ba | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a581d1 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a584ab | `cmp r15d, 0x1` | 0x180a58c39 |
| 0x180a588df | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a588fe | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a58b11 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a58b2c | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a58e42 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a58e57 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a5905f | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a59080 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a59095 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a59151 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a59171 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a59186 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a59228 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a5923d | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a5925c | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a59271 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a5928c | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a592a5 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a5949b | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a594bc | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a594d1 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a59588 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a595a8 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a595bd | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a5960f | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a59624 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a5965d | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a59678 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a5969c | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a596af | `cmp r14d, 0x1` | 0x180a58c39 |
| 0x180a59911 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a59926 | `cmp eax, 0x1` | 0x180a58c39 |
| 0x180a59e48 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a59e69 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a59e7e | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a59f43 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a59f64 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a59f7c | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5a17a | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5a5af | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5a5c4 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5a5f2 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5a60a | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5a692 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5a6af | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5a6d3 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5a6e6 | `cmp r13d, 0x1` | 0x180a5abc9 |
| 0x180a5aeb5 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5aeba | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5b0a5 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5b104 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5b109 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5b249 | `cmp ebx, 0x1` | 0x180a5abc9 |
| 0x180a5b4b5 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5b4c9 | `cmp r15d, 0x1` | 0x180a5abc9 |
| 0x180a5b583 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5b74c | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5b75e | `cmp edi, 0x1` | 0x180a5abc9 |
| 0x180a5b874 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5b89b | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5baa7 | `cmp eax, 0x1` | 0x180a5abc9 |
| 0x180a5bab9 | `cmp edi, 0x1` | 0x180a5abc9 |

## ActionReason-enum cmp bound sites (imm=9/10/11 within ±0x2000 of anchor)

| VA | insn | imm | anchor xref |
|---|---|---|---|
| 0x180a5a920 | `cmp edx, 0xa` | 10 | 0x180a58c39 |

## Struct initializers (OnClientActionRequiredCallbackInfo shape: +0x00, +0x08, +0x10, +0x14, +0x18)

| anchor VA | first-store VA | base reg id | matched disps | all disps |
|---|---|---|---|---|
| 0x180a58c39 | 0x180a5860f | 35 | ['0x0', '0x8', '0x10', '0x14'] | ['0x0', '0x8', '0xc', '0x10', '0x14'] |
| 0x180a58c99 | 0x180a5860f | 35 | ['0x0', '0x8', '0x10', '0x14'] | ['0x0', '0x8', '0xc', '0x10', '0x14'] |

## Notes on Action-enum usage

The Action enum has only 2 values (Invalid=0, RemovePlayer=1), so the validator / switch bound is a `cmp eax, 1` or `cmp eax, 2` just before the dispatch to the registered notify holder.  The sites listed above sit within ±0x1000 of the `[AntiCheatServer] [ClientActionRequired] ...` format-string xref, i.e. inside the fire path.

The ActionReason enum (~11 values) is similarly used as `%i` in the format string; no exhaustive range check needed by the SDK since the runtime value is opaque to the server.
