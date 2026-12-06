# EOSSDK real notify-manager singleton discovery (Stage 40)

- source DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- image base: `0x180000000`
- Stage 29 arena singleton (NOT notify-manager): `0x182d41b68`
- holder vtable (Stage 20): `0x181bb55e8`
- Stage 34 invoke-site enclosing fns: **220**
- ancestor universe (<=3 hops upward): **588**

## 1. Candidate enumeration

- .data slots with >=1 writer, 8-byte aligned: **2380**
- after 1..3-writer filter: **2358**

## 2. Ranked candidates (top 40)

| rank | singleton VA | #W | #R | vtable VA | slots | fire slot | fire hits | anc hits | S34 readers | score |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `0x182d1c9e8` | 1 | 2 | `0x181cdf888` | 64 | `0x180a305b0` (off `0x20`) | 1 | 6 | 0 | 2501 |
| 2 | `0x182d11390` | 1 | 1 | `0x181cdf888` | 64 | `0x180a305b0` (off `0x20`) | 1 | 6 | 0 | 2501 |
| 3 | `0x182d41b68` | 1 | 54394 | `0x181c8cb40` | 64 | `0x180a28b90` (off `0x160`) | 1 | 0 | 382 | 1051 |
| 4 | `0x182c8a4c0` | 1 | 0 | `0x181d27ce8` | 64 | `0x1816ef660` (off `0x8`) | 2 | 0 | 0 | 1002 |
| 5 | `0x182d24c80` | 1 | 1 | `0x182b78d20` | 64 | `0x1818be980` (off `0x100`) | 2 | 0 | 0 | 1002 |
| 6 | `0x182c8a890` | 1 | 0 | `0x181d2a5f0` | 11 | `0x18170b580` (off `0x10`) | 1 | 0 | 0 | 1001 |
| 7 | `0x182d69bc0` | 1 | 26 | `0x181d2a5f0` | 11 | `0x18170b580` (off `0x10`) | 1 | 0 | 0 | 1001 |
| 8 | `0x182d73878` | 1 | 0 | `0x181bde4f8` | 13 | `0x180a28d00` (off `0x10`) | 1 | 0 | 0 | 1001 |
| 9 | `0x182d73880` | 1 | 0 | `0x181bde4f8` | 13 | `0x180a28d00` (off `0x10`) | 1 | 0 | 0 | 1001 |
| 10 | `0x182d73888` | 1 | 0 | `0x181bde4f8` | 13 | `0x180a28d00` (off `0x10`) | 1 | 0 | 0 | 1001 |
| 11 | `0x182d738a0` | 1 | 0 | `0x181bde4f8` | 13 | `0x180a28d00` (off `0x10`) | 1 | 0 | 0 | 1001 |
| 12 | `0x182d24b30` | 1 | 1 | `0x182b77678` | 9 | `0x1818b2390` (off `0x8`) | 1 | 0 | 0 | 1001 |
| 13 | `0x182c7ee50` | 1 | 0 | `0x181c8d1a0` | 17 | `0x180a28eb0` (off `0x20`) | 1 | 0 | 0 | 1001 |
| 14 | `0x182d11490` | 2 | 1 | `0x181cdf538` | 64 | `0x1813666c0` (off `0x138`) | 2 | 0 | 0 | 992 |
| 15 | `0x182c7b328` | 2 | 0 | `0x181c8cb40` | 64 | `0x180a28b90` (off `0x160`) | 1 | 0 | 0 | 991 |
| 16 | `0x182c72540` | 1 | 11009 | - | 0 | - | 0 | 0 | 11 | 11 |
| 17 | `0x182d7c798` | 1 | 4 | - | 0 | - | 0 | 0 | 3 | 3 |
| 18 | `0x182cd6d78` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 19 | `0x182d73618` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 20 | `0x182d735e8` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 21 | `0x182d73638` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 22 | `0x182d73710` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 23 | `0x182d73738` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 24 | `0x182cd6f78` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 25 | `0x182d73800` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 26 | `0x182d73830` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 27 | `0x182cd6f68` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 28 | `0x182d73810` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 29 | `0x182d73818` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 30 | `0x182d73a60` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 31 | `0x182d738d0` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 32 | `0x182d73a98` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 33 | `0x182cd7090` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 34 | `0x182cd7098` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 35 | `0x182d73b50` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 36 | `0x182d73b18` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 37 | `0x182d73b10` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 38 | `0x182d73b28` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 39 | `0x182d73b78` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |
| 40 | `0x182d73b38` | 1 | 2 | - | 0 | - | 0 | 0 | 2 | 2 |

## 3. Winner

- **singleton VA:** `0x182d1c9e8`
- **writers:** 1
- **readers:** 2
- **address-takers:** 0
- **vtable VA:** `0x181cdf888` (section `.rdata`)
- **vtable slots:** 64
- **FIRE slot:** index 4 (off `0x20`) -> fn `0x180a305b0` (body contains 1 `call [reg+0x18]` sites)
- **ancestor hits:** 6
- **readers landing in Stage 34 enclosing-fn set:** 0
- **total score:** 2501

## 4. Winner's vtable

| idx | off | fn VA | enc fn | fire hits | ancestor of Stage34? |
|---|---|---|---|---|---|
| 0 | `0x0` | `0x181394550` | `0x181394550` | 0 | False |
| 1 | `0x8` | `0x1809dbeb0` | `0x1809dbeb0` | 0 | False |
| 2 | `0x10` | `0x180a00050` | `0x180a00050` | 0 | False |
| 3 | `0x18` | `0x180a2d1b0` | `0x180a2d1b0` | 0 | False |
| 4 | `0x20` | `0x180a305b0` | `0x180a305b0` | 1 | True |
| 5 | `0x28` | `0x1813bf0e0` | `0x1813bf0e0` | 0 | False |
| 6 | `0x30` | `0x181a6e1a8` | `0x181a6e1a8` | 0 | False |
| 7 | `0x38` | `0x180a2d1b0` | `0x180a2d1b0` | 0 | False |
| 8 | `0x40` | `0x180a305b0` | `0x180a305b0` | 1 | True |
| 9 | `0x48` | `0x1813bf0e0` | `0x1813bf0e0` | 0 | False |
| 10 | `0x50` | `0x1813b7a00` | `0x1813b7a00` | 0 | False |
| 11 | `0x58` | `0x180a28d00` | `0x180a28d00` | 1 | False |
| 12 | `0x60` | `0x180a305b0` | `0x180a305b0` | 1 | True |
| 13 | `0x68` | `0x1813b8a70` | `0x1813b8a70` | 0 | False |
| 14 | `0x70` | `0x181394670` | `0x181394670` | 0 | False |
| 15 | `0x78` | `0x1809dbeb0` | `0x1809dbeb0` | 0 | False |
| 16 | `0x80` | `0x181394630` | `0x181394630` | 0 | False |
| 17 | `0x88` | `0x1809dbeb0` | `0x1809dbeb0` | 0 | False |
| 18 | `0x90` | `0x1813c48a0` | `0x1813c48a0` | 0 | False |
| 19 | `0x98` | `0x180a28bc0` | `0x180a28bc0` | 1 | False |
| 20 | `0xa0` | `0x1813b1cc0` | `0x1813b1cc0` | 0 | False |
| 21 | `0xa8` | `0x180a28d00` | `0x180a28d00` | 1 | False |
| 22 | `0xb0` | `0x180a28eb0` | `0x180a28eb0` | 1 | False |
| 23 | `0xb8` | `0x1813b7170` | `0x1813b7170` | 0 | False |
| 24 | `0xc0` | `0x1813c36e0` | `0x1813c36e0` | 0 | False |
| 25 | `0xc8` | `0x180a2d1b0` | `0x180a2d1b0` | 0 | False |
| 26 | `0xd0` | `0x180a305b0` | `0x180a305b0` | 1 | True |
| 27 | `0xd8` | `0x18132d390` | `0x18132d390` | 0 | False |
| 28 | `0xe0` | `0x181396890` | `0x181396890` | 0 | False |
| 29 | `0xe8` | `0x1809dbeb0` | `0x1809dbeb0` | 0 | False |
| 30 | `0xf0` | `0x180a1c580` | `0x180a1c580` | 0 | False |
| 31 | `0xf8` | `0x1810093b0` | `0x1810093b0` | 0 | False |
| 32 | `0x100` | `0x1813945b0` | `0x1813945b0` | 0 | False |
| 33 | `0x108` | `0x1809dbeb0` | `0x1809dbeb0` | 0 | False |
| 34 | `0x110` | `0x181a6e1a8` | `0x181a6e1a8` | 0 | False |
| 35 | `0x118` | `0x180a2d1b0` | `0x180a2d1b0` | 0 | False |
| 36 | `0x120` | `0x180a28eb0` | `0x180a28eb0` | 1 | False |
| 37 | `0x128` | `0x1813b71c0` | `0x1813b71c0` | 0 | False |
| 38 | `0x130` | `0x1813b1c00` | `0x1813b1c00` | 0 | False |
| 39 | `0x138` | `0x180a2d1b0` | `0x180a2d1b0` | 0 | False |
| 40 | `0x140` | `0x180a28eb0` | `0x180a28eb0` | 1 | False |
| 41 | `0x148` | `0x1813b71c0` | `0x1813b71c0` | 0 | False |
| 42 | `0x150` | `0x181394460` | `0x181394460` | 0 | False |
| 43 | `0x158` | `0x1809dbeb0` | `0x1809dbeb0` | 0 | False |
| 44 | `0x160` | `0x1813b1f60` | `0x1813b1f60` | 0 | False |
| 45 | `0x168` | `0x180a2d1b0` | `0x180a2d1b0` | 0 | False |
| 46 | `0x170` | `0x180a305b0` | `0x180a305b0` | 1 | True |
| 47 | `0x178` | `0x1813b7050` | `0x1813b7050` | 0 | False |
| 48 | `0x180` | `0x180a00050` | `0x180a00050` | 0 | False |
| 49 | `0x188` | `0x180a28d00` | `0x180a28d00` | 1 | False |
| 50 | `0x190` | `0x180a28cf0` | `0x180a28cf0` | 1 | False |
| 51 | `0x198` | `0x180bb3fc0` | `0x180bb3fc0` | 0 | False |
| 52 | `0x1a0` | `0x181a6e1a8` | `0x181a6e1a8` | 0 | False |
| 53 | `0x1a8` | `0x180a28d00` | `0x180a28d00` | 1 | False |
| 54 | `0x1b0` | `0x180a28eb0` | `0x180a28eb0` | 1 | False |
| 55 | `0x1b8` | `0x1813b70f0` | `0x1813b70f0` | 0 | False |
| 56 | `0x1c0` | `0x1813b1340` | `0x1813b1340` | 0 | False |
| 57 | `0x1c8` | `0x180a2d1b0` | `0x180a2d1b0` | 0 | False |
| 58 | `0x1d0` | `0x180a305b0` | `0x180a305b0` | 1 | True |
| 59 | `0x1d8` | `0x180c2b650` | `0x180c2b650` | 0 | False |
| 60 | `0x1e0` | `0x1813b2470` | `0x1813b2470` | 0 | False |
| 61 | `0x1e8` | `0x180a28d00` | `0x180a28d00` | 1 | False |
| 62 | `0x1f0` | `0x180a28eb0` | `0x180a28eb0` | 1 | False |
| 63 | `0x1f8` | `0x180a2b620` | `0x180a2b620` | 0 | False |

## 5. Dispatch flow

```
singleton @ 0x182d1c9e8
   mov rax, [rip+0x182d1c9e8]        ; load singleton pointer
   ; rax = vtable @ 0x181cdf888
   call [rax+0x20]            ; -> FIRE fn @ 0x180a305b0

FIRE fn body (sketch):
   for (holder in holder_list) {
       call [holder+0x18]              ; raw user-callback dispatch
   }
```

## 6. Register/dispatch flow (with observed VAs)

1. Any `EOS_AntiCheat*_AddNotify*` API constructs a holder (vtable `0x181bb55e8`), stores the user callback at `[holder+0x18]`, and inserts it into the manager's holder list (via one of the other vtable slots).
2. On signed-message verdict, the server/client state machine calls the FIRE slot `[vtable+0x20]` through the singleton `0x182d1c9e8`.
3. FIRE fn `0x180a305b0` iterates the holder list and invokes `call qword ptr [holder+0x18]` with (`holder[0x20]` = ClientData, `&EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo`).
4. This matches **6** of the vtable slots with callers reaching the Stage 34 invoke-site enclosing-fn set, confirming the dispatch path.
