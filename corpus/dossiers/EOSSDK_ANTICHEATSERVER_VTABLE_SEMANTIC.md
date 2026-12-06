# EOSSDK AntiCheatServer impl-class vtable - full 128-slot semantic labeling

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll` (47839632 bytes)
- ImageBase: `0x180000000`
- Impl vtable base: `0x181bb4930` (section `.rdata`)
- Server sub-object vtable at `0x181bb4b80` = impl + `0x250`
- Pin source: `stage61-constant`
- Slots read: **128** (0x0 .. 0x3f8)

## 1. Structural layout

- `0x0 .. 0x248` (74 slots)  primary-base impl-class methods (C++ class behind the C API)
- `0x250 .. 0x3f8` (54 slots)  AntiCheatServer interface sub-object (28 public methods + padding)

The interface is a secondary C++ base: the derived object stores its `AntiCheatServer*` sub-object pointer at offset `+0x250`, so each public export's thunk does `mov rcx,[rcx]; mov rax,[rcx]; call [rax+N]` where `N` is the slot offset WITHIN the sub-object vtable. That `N` added to `0x250` gives the slot's offset in this impl-class table.

## 2. Server exports mapped into this impl-class vtable

| export | sub_off | impl_off | impl_slot_va | func_va | category |
|--------|---------|----------|--------------|---------|----------|
| AddNotifyMessageToClient | 0x0 | 0x250 | `0x181bb4b80` | `0x180a1de30` | notify |
| AddNotifyClientActionRequired | 0x10 | 0x260 | `0x181bb4b90` | `0x180a28920` | notify |
| RemoveNotifyClientActionRequired | 0x18 | 0x268 | `0x181bb4b98` | `0x180a28d00` | notify |
| AddNotifyClientAuthStatusChanged | 0x20 | 0x270 | `0x181bb4ba0` | `0x180a28eb0` | notify |
| RemoveNotifyClientAuthStatusChanged | 0x28 | 0x278 | `0x181bb4ba8` | `0x180a2b620` | notify |
| BeginSession | 0x30 | 0x280 | `0x181bb4bb0` | `0x181a6e1a8` | session |
| EndSession | 0x38 | 0x288 | `0x181bb4bb8` | `0x181a6e1a8` | session |
| RegisterClient | 0x40 | 0x290 | `0x181bb4bc0` | `0x180a305b0` | client |
| UnregisterClient | 0x48 | 0x298 | `0x181bb4bc8` | `0x180a30a80` | client |
| ReceiveMessageFromClient | 0x50 | 0x2a0 | `0x181bb4bd0` | `0x180a1c580` | receive |
| SetClientDetails | 0x58 | 0x2a8 | `0x181bb4bd8` | `0x181a6e1a8` | client |
| SetGameSessionId | 0x60 | 0x2b0 | `0x181bb4be0` | `0x181a6e1a8` | session |
| SetClientNetworkState | 0x68 | 0x2b8 | `0x181bb4be8` | `0x181a6e1a8` | client |
| GetProtectMessageOutputLength | 0x70 | 0x2c0 | `0x181bb4bf0` | `0x181a6e1a8` | unprotect |
| ProtectMessage | 0x78 | 0x2c8 | `0x181bb4bf8` | `0x1809dbf80` | unprotect |
| UnprotectMessage | 0x80 | 0x2d0 | `0x181bb4c00` | `0x181a6e1a8` | unprotect |
| RegisterEvent | 0x88 | 0x2d8 | `0x181bb4c08` | `0x180a19110` | register-event |
| LogEvent | 0x90 | 0x2e0 | `0x181bb4c10` | `0x181a6e1a8` | log |
| LogGameRoundStart | 0x98 | 0x2e8 | `0x181bb4c18` | `0x181a6e1a8` | log |
| LogGameRoundEnd | 0xa0 | 0x2f0 | `0x181bb4c20` | `0x181a6e1a8` | log |
| LogPlayerSpawn | 0xa8 | 0x2f8 | `0x181bb4c28` | `0x181a6e1a8` | log |
| LogPlayerDespawn | 0xb0 | 0x300 | `0x181bb4c30` | `0x1809dbeb0` | log |
| LogPlayerRevive | 0xb8 | 0x308 | `0x181bb4c38` | `0x640025` | log |
| LogPlayerTick | 0xc0 | 0x310 | `0x181bb4c40` | `0x0` | log |
| LogPlayerUseWeapon | 0xc8 | 0x318 | `0x181bb4c48` | `0x180a28c70` | log |
| LogPlayerUseAbility | 0xd0 | 0x320 | `0x181bb4c50` | `0x1809dbeb0` | log |
| LogPlayerTakeDamage | 0xd8 | 0x328 | `0x181bb4c58` | `0x180a28ab0` | log |

## 3. Groupings

### session slots (3)

- `0x280`  Server::BeginSession
- `0x288`  Server::EndSession
- `0x2b0`  Server::SetGameSessionId

### client slots (4)

- `0x290`  Server::RegisterClient
- `0x298`  Server::UnregisterClient
- `0x2a8`  Server::SetClientDetails
- `0x2b8`  Server::SetClientNetworkState

### notify slots (5)

- `0x250`  Server::AddNotifyMessageToClient
- `0x260`  Server::AddNotifyClientActionRequired
- `0x268`  Server::RemoveNotifyClientActionRequired
- `0x270`  Server::AddNotifyClientAuthStatusChanged
- `0x278`  Server::RemoveNotifyClientAuthStatusChanged

### log slots (10)

- `0x2e0`  Server::LogEvent
- `0x2e8`  Server::LogGameRoundStart
- `0x2f0`  Server::LogGameRoundEnd
- `0x2f8`  Server::LogPlayerSpawn
- `0x300`  Server::LogPlayerDespawn
- `0x308`  Server::LogPlayerRevive
- `0x310`  Server::LogPlayerTick
- `0x318`  Server::LogPlayerUseWeapon
- `0x320`  Server::LogPlayerUseAbility
- `0x328`  Server::LogPlayerTakeDamage

### unprotect slots (3)

- `0x2c0`  Server::GetProtectMessageOutputLength
- `0x2c8`  Server::ProtectMessage
- `0x2d0`  Server::UnprotectMessage

### receive slots (1)

- `0x2a0`  Server::ReceiveMessageFromClient

### register-event slots (1)

- `0x2d8`  Server::RegisterEvent

## 4. Full 128-slot table

| idx | impl_off | slot_va | func_va | section | category | label |
|-----|----------|---------|---------|---------|----------|-------|
| 0 | 0x0 | `0x181bb4930` | `0x1809f1010` | .text | impl-session | touches notify-manager singleton |
| 1 | 0x8 | `0x181bb4938` | `0x181a6e1a8` | .text | shared-stub | shared delay-import forwarder |
| 2 | 0x10 | `0x181bb4940` | `0x181a6e1a8` | .text | shared-stub | shared delay-import forwarder |
| 3 | 0x18 | `0x181bb4948` | `0x1809f0fa0` | .text | impl-composite | multi-call impl method |
| 4 | 0x20 | `0x181bb4950` | `0x181a6e1a8` | .text | shared-stub | shared delay-import forwarder |
| 5 | 0x28 | `0x181bb4958` | `0x181a6e1a8` | .text | shared-stub | shared delay-import forwarder |
| 6 | 0x30 | `0x181bb4960` | `0x180a28cf0` | .text | impl-prim | primary impl method |
| 7 | 0x38 | `0x181bb4968` | `0x180a2b490` | .text | impl-session | touches notify-manager singleton |
| 8 | 0x40 | `0x181bb4970` | `0x180a1de50` | .text | refcount | refcount / lock-primitive helper |
| 9 | 0x48 | `0x181bb4978` | `0x1809db1d0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 10 | 0x50 | `0x181bb4980` | `0x180a30390` | .text | impl-session | touches notify-manager singleton |
| 11 | 0x58 | `0x181bb4988` | `0x1809f0aa0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 12 | 0x60 | `0x181bb4990` | `0x1809dc3b0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 13 | 0x68 | `0x181bb4998` | `0x1809db1d0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 14 | 0x70 | `0x181bb49a0` | `0x1809db1d0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 15 | 0x78 | `0x181bb49a8` | `0x1809dc3b0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 16 | 0x80 | `0x181bb49b0` | `0x1809dc3c0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 17 | 0x88 | `0x181bb49b8` | `0x1809db1d0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 18 | 0x90 | `0x181bb49c0` | `0x1809f0ab0` | .text | impl-prim | primary impl method |
| 19 | 0x98 | `0x181bb49c8` | `0x180a126b0` | .text | refcount | refcount / lock-primitive helper |
| 20 | 0xa0 | `0x181bb49d0` | `0x180a12200` | .text | refcount | refcount / lock-primitive helper |
| 21 | 0xa8 | `0x181bb49d8` | `0x180a28d20` | .text | impl-data | touches .data global (1 refs) |
| 22 | 0xb0 | `0x181bb49e0` | `0x1809dbeb0` | .text | impl-session | touches notify-manager singleton |
| 23 | 0xb8 | `0x181bb49e8` | `0x181a6e1a8` | .text | shared-stub | shared delay-import forwarder |
| 24 | 0xc0 | `0x181bb49f0` | `0x180a28d00` | .text | trivial | small stub (likely getter/setter/dtor) |
| 25 | 0xc8 | `0x181bb49f8` | `0x180a28cf0` | .text | impl-prim | primary impl method |
| 26 | 0xd0 | `0x181bb4a00` | `0x180a2b4d0` | .text | refcount | refcount / lock-primitive helper |
| 27 | 0xd8 | `0x181bb4a08` | `0x180a16690` | .text | impl-session | touches notify-manager singleton |
| 28 | 0xe0 | `0x181bb4a10` | `0x180a30310` | .text | impl-session | touches notify-manager singleton |
| 29 | 0xe8 | `0x181bb4a18` | `0x180a25d20` | .text | impl-prim | primary impl method |
| 30 | 0xf0 | `0x181bb4a20` | `0x180a25d10` | .text | impl-prim | primary impl method |
| 31 | 0xf8 | `0x181bb4a28` | `0x1809dc3c0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 32 | 0x100 | `0x181bb4a30` | `0x1809dc3c0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 33 | 0x108 | `0x181bb4a38` | `0x1809dccd0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 34 | 0x110 | `0x181bb4a40` | `0x180a25de0` | .text | impl-prim | primary impl method |
| 35 | 0x118 | `0x181bb4a48` | `0x180a25d70` | .text | impl-prim | primary impl method |
| 36 | 0x120 | `0x181bb4a50` | `0x180a25da0` | .text | impl-prim | primary impl method |
| 37 | 0x128 | `0x181bb4a58` | `0x180a25d90` | .text | impl-prim | primary impl method |
| 38 | 0x130 | `0x181bb4a60` | `0x180a25d40` | .text | impl-prim | primary impl method |
| 39 | 0x138 | `0x181bb4a68` | `0x180a25d30` | .text | impl-prim | primary impl method |
| 40 | 0x140 | `0x181bb4a70` | `0x180a25d80` | .text | impl-prim | primary impl method |
| 41 | 0x148 | `0x181bb4a78` | `0x180a25dc0` | .text | impl-prim | primary impl method |
| 42 | 0x150 | `0x181bb4a80` | `0x180a25d50` | .text | impl-prim | primary impl method |
| 43 | 0x158 | `0x181bb4a88` | `0x180a25db0` | .text | impl-prim | primary impl method |
| 44 | 0x160 | `0x181bb4a90` | `0x181a6e1a8` | .text | shared-stub | shared delay-import forwarder |
| 45 | 0x168 | `0x181bb4a98` | `0x181a6e1a8` | .text | shared-stub | shared delay-import forwarder |
| 46 | 0x170 | `0x181bb4aa0` | `0x180a28eb0` | .text | impl-session | touches notify-manager singleton |
| 47 | 0x178 | `0x181bb4aa8` | `0x180a2b580` | .text | impl-session | touches notify-manager singleton |
| 48 | 0x180 | `0x181bb4ab0` | `0x1809dc480` | .text | refcount | refcount / lock-primitive helper |
| 49 | 0x188 | `0x181bb4ab8` | `0x1809dc330` | .text | impl-data | touches .data global (3 refs) |
| 50 | 0x190 | `0x181bb4ac0` | `0x1809dc3b0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 51 | 0x198 | `0x181bb4ac8` | `0x1809db1d0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 52 | 0x1a0 | `0x181bb4ad0` | `0x1809db1d0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 53 | 0x1a8 | `0x181bb4ad8` | `0x1809dc3b0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 54 | 0x1b0 | `0x181bb4ae0` | `0x1809dc3c0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 55 | 0x1b8 | `0x181bb4ae8` | `0x1809db1d0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 56 | 0x1c0 | `0x181bb4af0` | `0x1809dc3d0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 57 | 0x1c8 | `0x181bb4af8` | `0x1809dc3e0` | .text | refcount | refcount / lock-primitive helper |
| 58 | 0x1d0 | `0x181bb4b00` | `0x1809dc3f0` | .text | refcount | refcount / lock-primitive helper |
| 59 | 0x1d8 | `0x181bb4b08` | `0x180a30390` | .text | impl-session | touches notify-manager singleton |
| 60 | 0x1e0 | `0x181bb4b10` | `0x1809f0aa0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 61 | 0x1e8 | `0x181bb4b18` | `0x1809dc3b0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 62 | 0x1f0 | `0x181bb4b20` | `0x1809db1d0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 63 | 0x1f8 | `0x181bb4b28` | `0x1809db1d0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 64 | 0x200 | `0x181bb4b30` | `0x1809dc3b0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 65 | 0x208 | `0x181bb4b38` | `0x1809dc3c0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 66 | 0x210 | `0x181bb4b40` | `0x1809db1d0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 67 | 0x218 | `0x181bb4b48` | `0x1809f0ae0` | .text | impl-prim | primary impl method |
| 68 | 0x220 | `0x181bb4b50` | `0x180a126b0` | .text | refcount | refcount / lock-primitive helper |
| 69 | 0x228 | `0x181bb4b58` | `0x180a12200` | .text | refcount | refcount / lock-primitive helper |
| 70 | 0x230 | `0x181bb4b60` | `0x180a00050` | .text | trivial | small stub (likely getter/setter/dtor) |
| 71 | 0x238 | `0x181bb4b68` | `0x180a2d1b0` | .text | trivial | small stub (likely getter/setter/dtor) |
| 72 | 0x240 | `0x181bb4b70` | `0x180a28eb0` | .text | impl-session | touches notify-manager singleton |
| 73 | 0x248 | `0x181bb4b78` | `0x180a2ee40` | .text | impl-session | touches notify-manager singleton |
| 74 | 0x250 | `0x181bb4b80` | `0x180a1de30` | .text | notify | Server::AddNotifyMessageToClient |
| 75 | 0x258 | `0x181bb4b88` | `0x1809db1d0` | .text | sub-object-tail | [sub_off=0x8 unmapped] |
| 76 | 0x260 | `0x181bb4b90` | `0x180a28920` | .text | notify | Server::AddNotifyClientActionRequired |
| 77 | 0x268 | `0x181bb4b98` | `0x180a28d00` | .text | notify | Server::RemoveNotifyClientActionRequired |
| 78 | 0x270 | `0x181bb4ba0` | `0x180a28eb0` | .text | notify | Server::AddNotifyClientAuthStatusChanged |
| 79 | 0x278 | `0x181bb4ba8` | `0x180a2b620` | .text | notify | Server::RemoveNotifyClientAuthStatusChanged |
| 80 | 0x280 | `0x181bb4bb0` | `0x181a6e1a8` | .text | session | Server::BeginSession |
| 81 | 0x288 | `0x181bb4bb8` | `0x181a6e1a8` | .text | session | Server::EndSession |
| 82 | 0x290 | `0x181bb4bc0` | `0x180a305b0` | .text | client | Server::RegisterClient |
| 83 | 0x298 | `0x181bb4bc8` | `0x180a30a80` | .text | client | Server::UnregisterClient |
| 84 | 0x2a0 | `0x181bb4bd0` | `0x180a1c580` | .text | receive | Server::ReceiveMessageFromClient |
| 85 | 0x2a8 | `0x181bb4bd8` | `0x181a6e1a8` | .text | client | Server::SetClientDetails |
| 86 | 0x2b0 | `0x181bb4be0` | `0x181a6e1a8` | .text | session | Server::SetGameSessionId |
| 87 | 0x2b8 | `0x181bb4be8` | `0x181a6e1a8` | .text | client | Server::SetClientNetworkState |
| 88 | 0x2c0 | `0x181bb4bf0` | `0x181a6e1a8` | .text | unprotect | Server::GetProtectMessageOutputLength |
| 89 | 0x2c8 | `0x181bb4bf8` | `0x1809dbf80` | .text | unprotect | Server::ProtectMessage |
| 90 | 0x2d0 | `0x181bb4c00` | `0x181a6e1a8` | .text | unprotect | Server::UnprotectMessage |
| 91 | 0x2d8 | `0x181bb4c08` | `0x180a19110` | .text | register-event | Server::RegisterEvent |
| 92 | 0x2e0 | `0x181bb4c10` | `0x181a6e1a8` | .text | log | Server::LogEvent |
| 93 | 0x2e8 | `0x181bb4c18` | `0x181a6e1a8` | .text | log | Server::LogGameRoundStart |
| 94 | 0x2f0 | `0x181bb4c20` | `0x181a6e1a8` | .text | log | Server::LogGameRoundEnd |
| 95 | 0x2f8 | `0x181bb4c28` | `0x181a6e1a8` | .text | log | Server::LogPlayerSpawn |
| 96 | 0x300 | `0x181bb4c30` | `0x1809dbeb0` | .text | log | Server::LogPlayerDespawn |
| 97 | 0x308 | `0x181bb4c38` | `0x640025` | ? | log | Server::LogPlayerRevive |
| 98 | 0x310 | `0x181bb4c40` | `0x0` | ? | log | Server::LogPlayerTick |
| 99 | 0x318 | `0x181bb4c48` | `0x180a28c70` | .text | log | Server::LogPlayerUseWeapon |
| 100 | 0x320 | `0x181bb4c50` | `0x1809dbeb0` | .text | log | Server::LogPlayerUseAbility |
| 101 | 0x328 | `0x181bb4c58` | `0x180a28ab0` | .text | log | Server::LogPlayerTakeDamage |
| 102 | 0x330 | `0x181bb4c60` | `0x180a28d00` | .text | sub-object-tail | [sub_off=0xe0 unmapped] |
| 103 | 0x338 | `0x181bb4c68` | `0x180a28cf0` | .text | sub-object-tail | [sub_off=0xe8 unmapped] |
| 104 | 0x340 | `0x181bb4c70` | `0x180a2b490` | .text | sub-object-tail | [sub_off=0xf0 unmapped] |
| 105 | 0x348 | `0x181bb4c78` | `0x180a28ea0` | .text | sub-object-tail | [sub_off=0xf8 unmapped] |
| 106 | 0x350 | `0x181bb4c80` | `0x1809dbeb0` | .text | sub-object-tail | [sub_off=0x100 unmapped] |
| 107 | 0x358 | `0x181bb4c88` | `0x181a6e1a8` | .text | sub-object-tail | [sub_off=0x108 unmapped] |
| 108 | 0x360 | `0x181bb4c90` | `0x181a6e1a8` | .text | sub-object-tail | [sub_off=0x110 unmapped] |
| 109 | 0x368 | `0x181bb4c98` | `0x181a6e1a8` | .text | sub-object-tail | [sub_off=0x118 unmapped] |
| 110 | 0x370 | `0x181bb4ca0` | `0x181a6e1a8` | .text | sub-object-tail | [sub_off=0x120 unmapped] |
| 111 | 0x378 | `0x181bb4ca8` | `0x181a6e1a8` | .text | sub-object-tail | [sub_off=0x128 unmapped] |
| 112 | 0x380 | `0x181bb4cb0` | `0x181a6e1a8` | .text | sub-object-tail | [sub_off=0x130 unmapped] |
| 113 | 0x388 | `0x181bb4cb8` | `0x181a6e1a8` | .text | sub-object-tail | [sub_off=0x138 unmapped] |
| 114 | 0x390 | `0x181bb4cc0` | `0x181a6e1a8` | .text | sub-object-tail | [sub_off=0x140 unmapped] |
| 115 | 0x398 | `0x181bb4cc8` | `0x181a6e1a8` | .text | sub-object-tail | [sub_off=0x148 unmapped] |
| 116 | 0x3a0 | `0x181bb4cd0` | `0x181a6e1a8` | .text | sub-object-tail | [sub_off=0x150 unmapped] |
| 117 | 0x3a8 | `0x181bb4cd8` | `0x181a6e1a8` | .text | sub-object-tail | [sub_off=0x158 unmapped] |
| 118 | 0x3b0 | `0x181bb4ce0` | `0x1` | ? | sub-object-tail | [sub_off=0x160 unmapped] |
| 119 | 0x3b8 | `0x181bb4ce8` | `0x180a2d1c0` | .text | sub-object-tail | [sub_off=0x168 unmapped] |
| 120 | 0x3c0 | `0x181bb4cf0` | `0x1809dbeb0` | .text | sub-object-tail | [sub_off=0x170 unmapped] |
| 121 | 0x3c8 | `0x181bb4cf8` | `0x181a6e1a8` | .text | sub-object-tail | [sub_off=0x178 unmapped] |
| 122 | 0x3d0 | `0x181bb4d00` | `0x180a2d1b0` | .text | sub-object-tail | [sub_off=0x180 unmapped] |
| 123 | 0x3d8 | `0x181bb4d08` | `0x180a305b0` | .text | sub-object-tail | [sub_off=0x188 unmapped] |
| 124 | 0x3e0 | `0x181bb4d10` | `0x180a30b30` | .text | sub-object-tail | [sub_off=0x190 unmapped] |
| 125 | 0x3e8 | `0x181bb4d18` | `0x180a28bd0` | .text | sub-object-tail | [sub_off=0x198 unmapped] |
| 126 | 0x3f0 | `0x181bb4d20` | `0x180a28bc0` | .text | sub-object-tail | [sub_off=0x1a0 unmapped] |
| 127 | 0x3f8 | `0x181bb4d28` | `0x1809db9b0` | .text | sub-object-tail | [sub_off=0x1a8 unmapped] |

## 5. Category counts

| category | n |
|----------|---|
| trivial | 28 |
| sub-object-tail | 27 |
| impl-prim | 16 |
| impl-session | 11 |
| log | 10 |
| refcount | 9 |
| shared-stub | 7 |
| notify | 5 |
| client | 4 |
| session | 3 |
| unprotect | 3 |
| impl-data | 2 |
| impl-composite | 1 |
| receive | 1 |
| register-event | 1 |

## 6. Ambiguous / tail slots

- slot 0x30
- slot 0xc8
- slot 0x110
- slot 0x258 (sub-object-tail)
- slot 0x330 (sub-object-tail)
- slot 0x338 (sub-object-tail)
- slot 0x340 (sub-object-tail)
- slot 0x348 (sub-object-tail)
- slot 0x350 (sub-object-tail)
- slot 0x358 (sub-object-tail)
- slot 0x360 (sub-object-tail)
- slot 0x368 (sub-object-tail)
- slot 0x370 (sub-object-tail)
- slot 0x378 (sub-object-tail)
- slot 0x380 (sub-object-tail)
- slot 0x388 (sub-object-tail)
- slot 0x390 (sub-object-tail)
- slot 0x398 (sub-object-tail)
- slot 0x3a0 (sub-object-tail)
- slot 0x3a8 (sub-object-tail)
- slot 0x3b0 (sub-object-tail)
- slot 0x3b8 (sub-object-tail)
- slot 0x3c0 (sub-object-tail)
- slot 0x3c8 (sub-object-tail)
- slot 0x3d0 (sub-object-tail)
- slot 0x3d8 (sub-object-tail)
- slot 0x3e0 (sub-object-tail)
- slot 0x3e8 (sub-object-tail)
- slot 0x3f0 (sub-object-tail)
- slot 0x3f8 (sub-object-tail)
