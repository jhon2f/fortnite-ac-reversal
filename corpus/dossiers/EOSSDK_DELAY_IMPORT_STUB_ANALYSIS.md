# EOSSDK Delay-Import Stub @ 0x181a6e1a8 — Analysis

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`  (47839632 bytes)
- ImageBase: `0x180000000`
- Stub VA: `0x181a6e1a8` (section `.text`)
- Server vtable base: `0x181bb4b80` (from Stage 72)

## 1. Stub disassembly and classification

```
0x0000000181a6e1a8: ff2572a70000             jmp      qword ptr [rip + 0xa772]
0x0000000181a6e1ae: ff257ca70000             jmp      qword ptr [rip + 0xa77c]
0x0000000181a6e1b4: ff2586a70000             jmp      qword ptr [rip + 0xa786]
0x0000000181a6e1ba: ff2590a70000             jmp      qword ptr [rip + 0xa790]
0x0000000181a6e1c0: ff2592a70000             jmp      qword ptr [rip + 0xa792]
0x0000000181a6e1c6: ff2594a70000             jmp      qword ptr [rip + 0xa794]
0x0000000181a6e1cc: ff2596a70000             jmp      qword ptr [rip + 0xa796]
0x0000000181a6e1d2: ff2598a70000             jmp      qword ptr [rip + 0xa798]
```

**Classification:** standard jump-table thunk — `jmp qword ptr [rip+disp32]`.

- Resolved jump target slot VA: `0x181a78920` (section `.rdata`)
- Slot value (8 bytes at that address): `0x2c60ec8`
- IAT import name: **`VCRUNTIME140.dll!_purecall`**

The stub is therefore a bona-fide PE import thunk: the compiler emitted `jmp [IAT_slot]` so that calls to that import compile to a near `call thunk` rather than `call [IAT]`. On this Fortnite *client-side* build the vtable slots for server-only EOS_AntiCheatServer_* methods are pointed straight at this thunk — effectively a redirect to the imported function.

## 2. Callers / vtable slots pointing at `0x181a6e1a8`

- .rdata 8-byte slots equal to `0x181a6e1a8` (anywhere in rdata): **2576**
- .text RIP-relative references to `0x181a6e1a8`: **0**

### .rdata slot occurrences

```
  0x181a7fb98
  0x181a7fba0
  0x181a805f0
  0x181a81148
  0x181a811a0
  0x181a81840
  0x181a81848
  0x181a81858
  0x181a81860
  0x181a81868
  0x181a81870
  0x181a818f0
  0x181a818f8
  0x181a81908
  0x181a81910
  0x181a81918
  0x181a81920
  0x181a81928
  0x181a81930
  0x181a81938
  0x181a81940
  0x181a81948
  0x181a81968
  0x181a81970
  0x181a81f70
  0x181a81f78
  0x181a823c0
  0x181a823c8
  0x181a82750
  0x181a82758
  0x181a83858
  0x181a83860
  0x181a83868
  0x181a83870
  0x181a83878
  0x181a83880
  0x181a83888
  0x181a838a0
  0x181a838a8
  0x181a838b0
  0x181a838b8
  0x181a838c0
  0x181a838c8
  0x181a838d0
  0x181a838d8
  0x181a85120
  0x181a85128
  0x181a85280
  0x181a85288
  0x181a854a0
  0x181a854a8
  0x181a86bb0
  0x181a86bb8
  0x181a86bc8
  0x181a86bd0
  0x181a86bd8
  0x181a86be0
  0x181a86be8
  0x181a86bf8
  0x181a86cb8
  0x181a87cd0
  0x181a87cd8
  0x181a87f90
  0x181a87f98
  ... (+2512 more)
```

### .text RIP-relative callers (first 64)


## 3. AntiCheatServer vtable slots stubbed to `0x181a6e1a8`

Walked `0x181bb4b80` for up to 48 slots. Slots pointing at the stub: **23**

| slot_idx | slot_offset | slot_va | server API (export) |
|----------|-------------|---------|---------------------|
| 6 | `0x30` | `0x181bb4bb0` | BeginSession |
| 7 | `0x38` | `0x181bb4bb8` | EndSession |
| 11 | `0x58` | `0x181bb4bd8` | SetClientDetails |
| 12 | `0x60` | `0x181bb4be0` | SetGameSessionId |
| 13 | `0x68` | `0x181bb4be8` | SetClientNetworkState |
| 14 | `0x70` | `0x181bb4bf0` | GetProtectMessageOutputLength |
| 16 | `0x80` | `0x181bb4c00` | UnprotectMessage |
| 18 | `0x90` | `0x181bb4c10` | LogEvent |
| 19 | `0x98` | `0x181bb4c18` | LogGameRoundStart |
| 20 | `0xa0` | `0x181bb4c20` | LogGameRoundEnd |
| 21 | `0xa8` | `0x181bb4c28` | LogPlayerSpawn |
| 33 | `0x108` | `0x181bb4c88` | (no export maps to this slot) |
| 34 | `0x110` | `0x181bb4c90` | (no export maps to this slot) |
| 35 | `0x118` | `0x181bb4c98` | (no export maps to this slot) |
| 36 | `0x120` | `0x181bb4ca0` | (no export maps to this slot) |
| 37 | `0x128` | `0x181bb4ca8` | (no export maps to this slot) |
| 38 | `0x130` | `0x181bb4cb0` | (no export maps to this slot) |
| 39 | `0x138` | `0x181bb4cb8` | (no export maps to this slot) |
| 40 | `0x140` | `0x181bb4cc0` | (no export maps to this slot) |
| 41 | `0x148` | `0x181bb4cc8` | (no export maps to this slot) |
| 42 | `0x150` | `0x181bb4cd0` | (no export maps to this slot) |
| 43 | `0x158` | `0x181bb4cd8` | (no export maps to this slot) |
| 47 | `0x178` | `0x181bb4cf8` | (no export maps to this slot) |

## 4. Full walked vtable (`0x181bb4b80`) for context

| idx | offset | slot_va | func_va | points_to_stub? | server API |
|-----|--------|---------|---------|-----------------|------------|
| 0 | `0x0` | `0x181bb4b80` | `0x180a1de30` |  | AddNotifyMessageToClient, RemoveNotifyMessageToClient |
| 1 | `0x8` | `0x181bb4b88` | `0x1809db1d0` |  |  |
| 2 | `0x10` | `0x181bb4b90` | `0x180a28920` |  | AddNotifyClientActionRequired |
| 3 | `0x18` | `0x181bb4b98` | `0x180a28d00` |  | RemoveNotifyClientActionRequired |
| 4 | `0x20` | `0x181bb4ba0` | `0x180a28eb0` |  | AddNotifyClientAuthStatusChanged |
| 5 | `0x28` | `0x181bb4ba8` | `0x180a2b620` |  | RemoveNotifyClientAuthStatusChanged |
| 6 | `0x30` | `0x181bb4bb0` | `0x181a6e1a8` | YES | BeginSession |
| 7 | `0x38` | `0x181bb4bb8` | `0x181a6e1a8` | YES | EndSession |
| 8 | `0x40` | `0x181bb4bc0` | `0x180a305b0` |  | RegisterClient |
| 9 | `0x48` | `0x181bb4bc8` | `0x180a30a80` |  | UnregisterClient |
| 10 | `0x50` | `0x181bb4bd0` | `0x180a1c580` |  | ReceiveMessageFromClient |
| 11 | `0x58` | `0x181bb4bd8` | `0x181a6e1a8` | YES | SetClientDetails |
| 12 | `0x60` | `0x181bb4be0` | `0x181a6e1a8` | YES | SetGameSessionId |
| 13 | `0x68` | `0x181bb4be8` | `0x181a6e1a8` | YES | SetClientNetworkState |
| 14 | `0x70` | `0x181bb4bf0` | `0x181a6e1a8` | YES | GetProtectMessageOutputLength |
| 15 | `0x78` | `0x181bb4bf8` | `0x1809dbf80` |  | ProtectMessage |
| 16 | `0x80` | `0x181bb4c00` | `0x181a6e1a8` | YES | UnprotectMessage |
| 17 | `0x88` | `0x181bb4c08` | `0x180a19110` |  | RegisterEvent |
| 18 | `0x90` | `0x181bb4c10` | `0x181a6e1a8` | YES | LogEvent |
| 19 | `0x98` | `0x181bb4c18` | `0x181a6e1a8` | YES | LogGameRoundStart |
| 20 | `0xa0` | `0x181bb4c20` | `0x181a6e1a8` | YES | LogGameRoundEnd |
| 21 | `0xa8` | `0x181bb4c28` | `0x181a6e1a8` | YES | LogPlayerSpawn |
| 22 | `0xb0` | `0x181bb4c30` | `0x1809dbeb0` |  | LogPlayerDespawn |
| 23 | `0xb8` | `0x181bb4c38` | `0x640025` |  | LogPlayerRevive |
| 24 | `0xc0` | `0x181bb4c40` | `0x0` |  | LogPlayerTick |
| 25 | `0xc8` | `0x181bb4c48` | `0x180a28c70` |  | LogPlayerUseWeapon |
| 26 | `0xd0` | `0x181bb4c50` | `0x1809dbeb0` |  | LogPlayerUseAbility |
| 27 | `0xd8` | `0x181bb4c58` | `0x180a28ab0` |  | LogPlayerTakeDamage |
| 28 | `0xe0` | `0x181bb4c60` | `0x180a28d00` |  |  |
| 29 | `0xe8` | `0x181bb4c68` | `0x180a28cf0` |  |  |
| 30 | `0xf0` | `0x181bb4c70` | `0x180a2b490` |  |  |
| 31 | `0xf8` | `0x181bb4c78` | `0x180a28ea0` |  |  |
| 32 | `0x100` | `0x181bb4c80` | `0x1809dbeb0` |  |  |
| 33 | `0x108` | `0x181bb4c88` | `0x181a6e1a8` | YES |  |
| 34 | `0x110` | `0x181bb4c90` | `0x181a6e1a8` | YES |  |
| 35 | `0x118` | `0x181bb4c98` | `0x181a6e1a8` | YES |  |
| 36 | `0x120` | `0x181bb4ca0` | `0x181a6e1a8` | YES |  |
| 37 | `0x128` | `0x181bb4ca8` | `0x181a6e1a8` | YES |  |
| 38 | `0x130` | `0x181bb4cb0` | `0x181a6e1a8` | YES |  |
| 39 | `0x138` | `0x181bb4cb8` | `0x181a6e1a8` | YES |  |
| 40 | `0x140` | `0x181bb4cc0` | `0x181a6e1a8` | YES |  |
| 41 | `0x148` | `0x181bb4cc8` | `0x181a6e1a8` | YES |  |
| 42 | `0x150` | `0x181bb4cd0` | `0x181a6e1a8` | YES |  |
| 43 | `0x158` | `0x181bb4cd8` | `0x181a6e1a8` | YES |  |
| 44 | `0x160` | `0x181bb4ce0` | `0x1` |  |  |
| 45 | `0x168` | `0x181bb4ce8` | `0x180a2d1c0` |  |  |
| 46 | `0x170` | `0x181bb4cf0` | `0x1809dbeb0` |  |  |
| 47 | `0x178` | `0x181bb4cf8` | `0x181a6e1a8` | YES |  |

## 5. Dedicated-server vs client build distinction

This client-side EOSSDK build routes 23 server-only EOS_AntiCheatServer_* methods through the shared jump-table thunk at `0x181a6e1a8`, which resolves to import `VCRUNTIME140.dll!_purecall`. A real dedicated-server build of EOSSDK-Win64-Shipping.dll would provide inline `.text` implementations for each of these slots instead of pointing them at the shared import thunk.

In the dedicated-server build of EOSSDK the following server-only methods would each have their own real `.text` implementation (encryption, event logging, session lifecycle, etc.):

- `0x30` — BeginSession
- `0x38` — EndSession
- `0x58` — SetClientDetails
- `0x60` — SetGameSessionId
- `0x68` — SetClientNetworkState
- `0x70` — GetProtectMessageOutputLength
- `0x80` — UnprotectMessage
- `0x90` — LogEvent
- `0x98` — LogGameRoundStart
- `0xa0` — LogGameRoundEnd
- `0xa8` — LogPlayerSpawn
- `0x108` — 
- `0x110` — 
- `0x118` — 
- `0x120` — 
- `0x128` — 
- `0x130` — 
- `0x138` — 
- `0x140` — 
- `0x148` — 
- `0x150` — 
- `0x158` — 
- `0x178` — 
