# EOSSDK REAL AntiCheat notify-fire hunt (Stage 103)

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- ImageBase: `0x180000000`
- Fire method VA: `0x180a12200` (subject vtable slot 0xa0)
- AntiCheatServer impl vtable: `0x181bb4930`
- AntiCheatServer sub-object vtable: `0x181bb4b80`
- AntiCheat holder vtable: `0x181bb55e8`
- Candidate fns scanned: **97**
- Event-string refs: **0**
- Vtable refs (AntiCheat*): **3**
- Notify-slot indirect calls: **150**
- Action-enum immediates: **160**
- Iterator-pattern fns (stride-0x28 + holder+0x18 + fire): **4**
- Candidate trampolines (score >= 1): **33**
- Full-chain trampolines (score >= 2 + iterator pattern): **4**

## 1. Context: what we were looking for

Stage 84 pinned the subject vtable slot 0xa0 fire method at `0x180a12200` and the iterator at `0x181053780`. Stage 84 then mistakenly labeled the iterator's single caller (`0x181034330`) as the AntiCheat notify-fire entry. Stage 91 enumerated that fn's 18 direct E8 callers; only 2 were labeled, and both were **Lobby**-subsystem (`FLobbyClient::PreShutdown` / `::Tick`). So `0x181034330` is a Lobby-helper iterator, not AntiCheat.

Stage 84 also observed **120 indirect `call [reg+0xa0]` sites** across 97 unique enclosing fns: one of those 97 IS the real AntiCheat notify-fire trampoline, and this stage hunts it.

## 2. Event-string references per fn

| fn | score | iter | event strings |
|----|------:|------|---------------|
| *(none)* | - | - | - |

## 3. AntiCheat vtable xref matches per fn

| fn | score | which vtable | sites |
|----|------:|--------------|-------|
| `0x181016520` | 23 | AntiCheat_holder | 0x181016b2b, 0x181016bd1, 0x181016d3c |

## 4. AntiCheat notify-slot indirect calls per fn

| fn | score | slot | label |
|----|------:|------|-------|
| `0x181016520` | 23 | 0x10 | AddNotifyClientActionRequired |
| `0x181016520` | 23 | 0x10 | AddNotifyClientActionRequired |
| `0x181016520` | 23 | 0x10 | AddNotifyClientActionRequired |
| `0x181016520` | 23 | 0x10 | AddNotifyClientActionRequired |
| `0x181016520` | 23 | 0x10 | AddNotifyClientActionRequired |
| `0x181016520` | 23 | 0x10 | AddNotifyClientActionRequired |
| `0x181016520` | 23 | 0x10 | AddNotifyClientActionRequired |
| `0x18100efa0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18100efa0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18100efa0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x181013b90` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x181013b90` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x181013b90` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x181013b90` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18103bd90` | 15 | 0x20 | AddNotifyClientAuthStatusChanged |
| `0x18103bd90` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18103bd90` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18103bd90` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18103bd90` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18103bd90` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x18186cbc0` | 15 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x28 | RemoveNotifyClientAuthStatusChanged |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x28 | RemoveNotifyClientAuthStatusChanged |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x28 | RemoveNotifyClientAuthStatusChanged |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x28 | RemoveNotifyClientAuthStatusChanged |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x28 | RemoveNotifyClientAuthStatusChanged |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x28 | RemoveNotifyClientAuthStatusChanged |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x28 | RemoveNotifyClientAuthStatusChanged |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181034330` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181275d44` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181275d44` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181275d44` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181275d44` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181275d44` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181275d44` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181275d44` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x181275d44` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x18136d8c2` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x18136d8c2` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x18136d8c2` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x18136d8c2` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x18136d8c2` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x18136d8c2` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x1813d0ad1` | 11 | 0x20 | AddNotifyClientAuthStatusChanged |
| `0x1813d0ad1` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x1813d0ad1` | 11 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18186e410` | 9 | 0x10 | AddNotifyClientActionRequired |
| `0x18100e3a6` | 8 | 0x10 | AddNotifyClientActionRequired |
| `0x18100e3a6` | 8 | 0x10 | AddNotifyClientActionRequired |
| `0x1813fc6d8` | 8 | 0x10 | AddNotifyClientActionRequired |
| `0x1813fc6d8` | 8 | 0x10 | AddNotifyClientActionRequired |
| `0x1818ca9f0` | 8 | 0x10 | AddNotifyClientActionRequired |
| `0x1818ca9f0` | 8 | 0x28 | RemoveNotifyClientAuthStatusChanged |
| `0x18171e7b0` | 7 | 0x10 | AddNotifyClientActionRequired |
| `0x18171e7b0` | 7 | 0x10 | AddNotifyClientActionRequired |
| `0x181795e90` | 7 | 0x10 | AddNotifyClientActionRequired |
| `0x181795e90` | 7 | 0x10 | AddNotifyClientActionRequired |
| `0x180ecf6d0` | 5 | 0x28 | RemoveNotifyClientAuthStatusChanged |
| `0x180ffc41e` | 5 | 0x10 | AddNotifyClientActionRequired |

## 4b. Iterator-pattern fns (stride-0x28 + [holder+0x18] + fire-slot call)

| fn | score | stride insns | holder+0x18 loads | fire sites |
|----|------:|-------------:|------------------:|-----------:|
| `0x18100efa0` | 15 | 1 | 2 | 2 |
| `0x181013b90` | 15 | 1 | 1 | 2 |
| `0x18103bd90` | 15 | 1 | 6 | 3 |
| `0x18186cbc0` | 15 | 1 | 1 | 1 |

## 5. Candidate fire trampolines ranked (top 20 by score)

| rank | fn | score | iter | fires | strs | vtbl | slots | enum |
|-----:|----|------:|------|------:|-----:|-----:|------:|-----:|
| 1 | `0x181016520` | 23 | - | 3 | 0 | 3 | 7 | 17 |
| 2 | `0x18100efa0` | 15 | Y | 2 | 0 | 0 | 3 | 18 |
| 3 | `0x181013b90` | 15 | Y | 2 | 0 | 0 | 4 | 15 |
| 4 | `0x18103bd90` | 15 | Y | 3 | 0 | 0 | 6 | 17 |
| 5 | `0x18186cbc0` | 15 | Y | 1 | 0 | 0 | 32 | 5 |
| 6 | `0x181034330` | 11 | - | 0 | 0 | 0 | 22 | 19 |
| 7 | `0x181275d44` | 11 | - | 1 | 0 | 0 | 8 | 2 |
| 8 | `0x18136d8c2` | 11 | - | 1 | 0 | 0 | 6 | 4 |
| 9 | `0x1813d0ad1` | 11 | - | 0 | 0 | 0 | 3 | 5 |
| 10 | `0x18186e410` | 9 | - | 1 | 0 | 0 | 47 | 0 |
| 11 | `0x18100e3a6` | 8 | - | 1 | 0 | 0 | 2 | 6 |
| 12 | `0x1813fc6d8` | 8 | - | 1 | 0 | 0 | 2 | 9 |
| 13 | `0x1818ca9f0` | 8 | - | 1 | 0 | 0 | 2 | 2 |
| 14 | `0x18171e7b0` | 7 | - | 1 | 0 | 0 | 2 | 1 |
| 15 | `0x181795e90` | 7 | - | 0 | 0 | 0 | 2 | 1 |
| 16 | `0x180ecf6d0` | 5 | - | 1 | 0 | 0 | 1 | 4 |
| 17 | `0x180ffc41e` | 5 | - | 1 | 0 | 0 | 1 | 8 |
| 18 | `0x181037a80` | 2 | - | 1 | 0 | 0 | 0 | 2 |
| 19 | `0x18145ca30` | 2 | - | 0 | 0 | 0 | 0 | 3 |
| 20 | `0x1814d8cd0` | 2 | - | 1 | 0 | 0 | 0 | 2 |

## 6. Callers of top candidates (direct E8 + .rdata qword + .text LEA)


### fn `0x181016520` (score 23, iter=-)

Direct E8 callers (1):
- `0x1810162a2` (.text)

### fn `0x18100efa0` (score 15, iter=Y)

- Direct E8 callers: *(none)*

.rdata qword refs (1):
- `0x181c7a410` (.rdata)

.text LEA refs (0):

### fn `0x181013b90` (score 15, iter=Y)

- Direct E8 callers: *(none)*

.rdata qword refs (1):
- `0x181c7a428` (.rdata)

.text LEA refs (0):

### fn `0x18103bd90` (score 15, iter=Y)

- Direct E8 callers: *(none)*

.rdata qword refs (0):

.text LEA refs (0):

### fn `0x18186cbc0` (score 15, iter=Y)

- Direct E8 callers: *(none)*

.rdata qword refs (1):
- `0x182b6c558` (.rdata)

.text LEA refs (0):

### fn `0x181034330` (score 11, iter=-)

Direct E8 callers (18):
- `0x18100fd06` (.text)
- `0x1810182f5` (.text)
- `0x18101a8d4` (.text)
- `0x18101c544` (.text)
- `0x18101e2e4` (.text)
- `0x181022ad4` (.text)
- `0x181024734` (.text)
- `0x181036917` (.text)
- `0x18103a4e9` (.text)
- `0x18103c948` (.text)
- `0x1810438ba` (.text)
- `0x181043e8a` (.text)
- `0x18104423a` (.text)
- `0x18104474a` (.text)
- `0x181044afa` (.text)
- `0x181045b4a` (.text)
- `0x18105a847` (.text)
- `0x181067278` (.text)

### fn `0x181275d44` (score 11, iter=-)

- Direct E8 callers: *(none)*

### fn `0x18136d8c2` (score 11, iter=-)

- Direct E8 callers: *(none)*

### fn `0x1813d0ad1` (score 11, iter=-)

- Direct E8 callers: *(none)*

### fn `0x18186e410` (score 9, iter=-)

- Direct E8 callers: *(none)*

### fn `0x18100e3a6` (score 8, iter=-)

- Direct E8 callers: *(none)*

### fn `0x1813fc6d8` (score 8, iter=-)

- Direct E8 callers: *(none)*

### fn `0x1818ca9f0` (score 8, iter=-)

Direct E8 callers (1):
- `0x1818c52e3` (.text)

### fn `0x18171e7b0` (score 7, iter=-)

- Direct E8 callers: *(none)*

### fn `0x181795e90` (score 7, iter=-)

- Direct E8 callers: *(none)*

### fn `0x180ecf6d0` (score 5, iter=-)

- Direct E8 callers: *(none)*

### fn `0x180ffc41e` (score 5, iter=-)

- Direct E8 callers: *(none)*

### fn `0x181037a80` (score 2, iter=-)

Direct E8 callers (2):
- `0x181038e08` (.text)
- `0x18103c3f2` (.text)

### fn `0x18145ca30` (score 2, iter=-)

- Direct E8 callers: *(none)*

### fn `0x1814d8cd0` (score 2, iter=-)

Direct E8 callers (3):
- `0x18161f486` (.text)
- `0x181622e2a` (.text)
- `0x181624ff0` (.text)

### fn `0x1818ab560` (score 2, iter=-)

- Direct E8 callers: *(none)*

## 7. Full chain: kernel-raise -> trampoline -> fire -> [holder+0x18]

**Highest-confidence trampoline: `0x18100efa0`** (score 15, iterator pattern: yes)

- Fire-call sites inside fn: 2
  - `0x18100f68d`: `call qword ptr [reg+0xa0]`
  - `0x18100f6a2`: `call qword ptr [reg+0xa0]`
- Stride-0x28 holder-advance LEAs: 1
  - `0x18100f633`: `lea reg, [rax + rax*4]` (* 8 = 0x28)
- `[holder+0x18]` user-callback loads: 2
  - `0x18100f795`
  - `0x18100fe7a`
- Event-string references: 0
- AntiCheat vtable xrefs: 0
- AntiCheat notify-slot indirect calls: 3
  - `0x18100fa38` -> slot 0x10 (AddNotifyClientActionRequired)
  - `0x18100fbfb` -> slot 0x10 (AddNotifyClientActionRequired)
  - `0x18101004d` -> slot 0x10 (AddNotifyClientActionRequired)

### Chain narrative

```
AntiCheat kernel-side evaluation decides `ActionRequired` on a client
        |
        v (E8 rel32 call, see direct_callers)
Trampoline  0x18100efa0
   | loads Subject* for the AntiCheat notify-event, iterates
   | holder list at stride 0x28, loading holder->user_callback at
   | +0x18, calling the fire method via vtable slot 0xa0:
        v
Fire method 0x180a12200  (subject vtable slot 0xa0)
   | builds CallbackInfo, calls holder->user_callback(client_data,
   | &CallbackInfo) exactly once per holder
        v
user ClientActionRequired / PeerActionRequired / ClientIntegrityViolated
callback registered via AddNotify*
```