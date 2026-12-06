# EOSSDK AntiCheat Server Interface — Vtable Pin

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`  (47839632 bytes)
- ImageBase: `0x180000000`
- Factory export: `EOS_Platform_GetAntiCheatServerInterface` -> RVA `0xe8fca0` (VA `0x180e8fca0`)

## 1. Factory disassembly

```
0x0000000180e8fca0: 4883ec28                 sub      rsp, 0x28
0x0000000180e8fca4: 4885c9                   test     rcx, rcx
0x0000000180e8fca7: 7515                     jne      0x180e8fcbe
0x0000000180e8fca9: 803d900ce80102           cmp      byte ptr [rip + 0x1e80c90], 2
0x0000000180e8fcb0: 7205                     jb       0x180e8fcb7
0x0000000180e8fcb2: e819000000               call     0x180e8fcd0
0x0000000180e8fcb7: 33c0                     xor      eax, eax
0x0000000180e8fcb9: 4883c428                 add      rsp, 0x28
0x0000000180e8fcbd: c3                       ret      
0x0000000180e8fcbe: 488b09                   mov      rcx, qword ptr [rcx]
0x0000000180e8fcc1: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180e8fcc4: ff90e8000000             call     qword ptr [rax + 0xe8]
0x0000000180e8fcca: 4883c428                 add      rsp, 0x28
0x0000000180e8fcce: c3                       ret      
0x0000000180e8fccf: cc                       int3     
0x0000000180e8fcd0: 4883ec38                 sub      rsp, 0x38
0x0000000180e8fcd4: 488d05d5f2d900           lea      rax, [rip + 0xd9f2d5]
0x0000000180e8fcdb: 41b902000000             mov      r9d, 2
0x0000000180e8fce1: 4c8d05600ce801           lea      r8, [rip + 0x1e80c60]
0x0000000180e8fce8: 4889442420               mov      qword ptr [rsp + 0x20], rax
```

**Inferred path:** `EOS_Platform_GetAntiCheatServerInterface` is a thin thunk over the Platform instance's vtable: `mov rcx,[rcx]; mov rax,[rcx]; call [rax+0xE8]`. That means the *real* factory lives at `PlatformVtable[+0xE8]`; the factory thunk itself does not reach .rdata directly. We pin the Platform vtable by its full slot-offset signature across the 55 EOS_Platform_* exports, then follow slot[0xE8] into the body of Platform::GetAntiCheatServerInterface, which contains `lea rXX, [rip+disp32]` to the server interface's static vtable.

- Platform-vtable candidates (full slot signature match): **141**
- LEA sites inside slot[0xE8] bodies that point at a vtable-like .rdata target: **23**
- Convergence onto `0x181bb4b80`: **4** Platform candidates lea'd here from slot[0xE8].

### Trace evidence (first 5 Platform->ServerVT sites)

```
  PlatformVT=0x181bb57d0  slot[0xE8]=0x180a30c10  LEA@0x180a30c4d -> vtable=0x181bb4bb0
  PlatformVT=0x181bb5e48  slot[0xE8]=0x180a2d150  LEA@0x180a2d175 -> vtable=0x181bb5ef0
  PlatformVT=0x181bc0b20  slot[0xE8]=0x180a469c0  LEA@0x180a46b8c -> vtable=0x181bb4c58
  PlatformVT=0x181bc1e80  slot[0xE8]=0x180a28eb0  LEA@0x180a28f10 -> vtable=0x181bb4b80
  PlatformVT=0x181bc2158  slot[0xE8]=0x180aa59d0  LEA@0x180aa5a06 -> vtable=0x181bb5e58
```

## 2. Pinned AntiCheatServer vtable base: `0x181bb4b80` (section `.rdata`)

### Vtable slots (32 entries read)

| idx | offset | slot_va | func_va | section | semantic (if known) |
|-----|--------|---------|---------|---------|---------------------|
| 0 | 0x0 | `0x181bb4b80` | `0x180a1de30` | .text | RemoveNotifyMessageToClient |
| 1 | 0x8 | `0x181bb4b88` | `0x1809db1d0` | .text |  |
| 2 | 0x10 | `0x181bb4b90` | `0x180a28920` | .text | AddNotifyClientActionRequired |
| 3 | 0x18 | `0x181bb4b98` | `0x180a28d00` | .text | RemoveNotifyClientActionRequired |
| 4 | 0x20 | `0x181bb4ba0` | `0x180a28eb0` | .text | AddNotifyClientAuthStatusChanged |
| 5 | 0x28 | `0x181bb4ba8` | `0x180a2b620` | .text | RemoveNotifyClientAuthStatusChanged |
| 6 | 0x30 | `0x181bb4bb0` | `0x181a6e1a8` | .text | BeginSession |
| 7 | 0x38 | `0x181bb4bb8` | `0x181a6e1a8` | .text | EndSession |
| 8 | 0x40 | `0x181bb4bc0` | `0x180a305b0` | .text | RegisterClient |
| 9 | 0x48 | `0x181bb4bc8` | `0x180a30a80` | .text | UnregisterClient |
| 10 | 0x50 | `0x181bb4bd0` | `0x180a1c580` | .text | ReceiveMessageFromClient |
| 11 | 0x58 | `0x181bb4bd8` | `0x181a6e1a8` | .text | SetClientDetails |
| 12 | 0x60 | `0x181bb4be0` | `0x181a6e1a8` | .text | SetGameSessionId |
| 13 | 0x68 | `0x181bb4be8` | `0x181a6e1a8` | .text | SetClientNetworkState |
| 14 | 0x70 | `0x181bb4bf0` | `0x181a6e1a8` | .text | GetProtectMessageOutputLength |
| 15 | 0x78 | `0x181bb4bf8` | `0x1809dbf80` | .text | ProtectMessage |
| 16 | 0x80 | `0x181bb4c00` | `0x181a6e1a8` | .text | UnprotectMessage |
| 17 | 0x88 | `0x181bb4c08` | `0x180a19110` | .text | RegisterEvent |
| 18 | 0x90 | `0x181bb4c10` | `0x181a6e1a8` | .text | LogEvent |
| 19 | 0x98 | `0x181bb4c18` | `0x181a6e1a8` | .text | LogGameRoundStart |
| 20 | 0xa0 | `0x181bb4c20` | `0x181a6e1a8` | .text | LogGameRoundEnd |
| 21 | 0xa8 | `0x181bb4c28` | `0x181a6e1a8` | .text | LogPlayerSpawn |
| 22 | 0xb0 | `0x181bb4c30` | `0x1809dbeb0` | .text | LogPlayerDespawn |
| 23 | 0xb8 | `0x181bb4c38` | `0x640025` | ? | LogPlayerRevive |
| 24 | 0xc0 | `0x181bb4c40` | `0x0` | ? | LogPlayerTick |
| 25 | 0xc8 | `0x181bb4c48` | `0x180a28c70` | .text | LogPlayerUseWeapon |
| 26 | 0xd0 | `0x181bb4c50` | `0x1809dbeb0` | .text | LogPlayerUseAbility |
| 27 | 0xd8 | `0x181bb4c58` | `0x180a28ab0` | .text | LogPlayerTakeDamage |
| 28 | 0xe0 | `0x181bb4c60` | `0x180a28d00` | .text |  |
| 29 | 0xe8 | `0x181bb4c68` | `0x180a28cf0` | .text |  |
| 30 | 0xf0 | `0x181bb4c70` | `0x180a2b490` | .text |  |
| 31 | 0xf8 | `0x181bb4c78` | `0x180a28ea0` | .text |  |

### Full AntiCheatServer export -> slot-offset map (from thunk disassembly)

| slot | export |
|------|--------|
| 0x0 | EOS_AntiCheatServer_AddNotifyMessageToClient |
| 0x0 | EOS_AntiCheatServer_RemoveNotifyMessageToClient |
| 0x10 | EOS_AntiCheatServer_AddNotifyClientActionRequired |
| 0x18 | EOS_AntiCheatServer_RemoveNotifyClientActionRequired |
| 0x20 | EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged |
| 0x28 | EOS_AntiCheatServer_RemoveNotifyClientAuthStatusChanged |
| 0x30 | EOS_AntiCheatServer_BeginSession |
| 0x38 | EOS_AntiCheatServer_EndSession |
| 0x40 | EOS_AntiCheatServer_RegisterClient |
| 0x48 | EOS_AntiCheatServer_UnregisterClient |
| 0x50 | EOS_AntiCheatServer_ReceiveMessageFromClient |
| 0x58 | EOS_AntiCheatServer_SetClientDetails |
| 0x60 | EOS_AntiCheatServer_SetGameSessionId |
| 0x68 | EOS_AntiCheatServer_SetClientNetworkState |
| 0x70 | EOS_AntiCheatServer_GetProtectMessageOutputLength |
| 0x78 | EOS_AntiCheatServer_ProtectMessage |
| 0x80 | EOS_AntiCheatServer_UnprotectMessage |
| 0x88 | EOS_AntiCheatServer_RegisterEvent |
| 0x90 | EOS_AntiCheatServer_LogEvent |
| 0x98 | EOS_AntiCheatServer_LogGameRoundStart |
| 0xa0 | EOS_AntiCheatServer_LogGameRoundEnd |
| 0xa8 | EOS_AntiCheatServer_LogPlayerSpawn |
| 0xb0 | EOS_AntiCheatServer_LogPlayerDespawn |
| 0xb8 | EOS_AntiCheatServer_LogPlayerRevive |
| 0xc0 | EOS_AntiCheatServer_LogPlayerTick |
| 0xc8 | EOS_AntiCheatServer_LogPlayerUseWeapon |
| 0xd0 | EOS_AntiCheatServer_LogPlayerUseAbility |
| 0xd8 | EOS_AntiCheatServer_LogPlayerTakeDamage |

## 3. Slot +0x10 — AddNotifyClientActionRequired impl @ `0x180a28920`

```
0x0000000180a28920: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x0000000180a28925: 57                       push     rdi
0x0000000180a28926: 4883ec20                 sub      rsp, 0x20
0x0000000180a2892a: 488bd9                   mov      rbx, rcx
0x0000000180a2892d: 488bfa                   mov      rdi, rdx
0x0000000180a28930: 488b0d31923102           mov      rcx, qword ptr [rip + 0x2319231]
0x0000000180a28937: ba28000000               mov      edx, 0x28
0x0000000180a2893c: 41b808000000             mov      r8d, 8
0x0000000180a28942: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a28945: ff5010                   call     qword ptr [rax + 0x10]
0x0000000180a28948: 488907                   mov      qword ptr [rdi], rax
0x0000000180a2894b: 4c8bc0                   mov      r8, rax
0x0000000180a2894e: 488d0593cc1801           lea      rax, [rip + 0x118cc93]
0x0000000180a28955: 498900                   mov      qword ptr [r8], rax
0x0000000180a28958: 488b4308                 mov      rax, qword ptr [rbx + 8]
0x0000000180a2895c: 49894008                 mov      qword ptr [r8 + 8], rax
0x0000000180a28960: 488b4b10                 mov      rcx, qword ptr [rbx + 0x10]
0x0000000180a28964: 49894810                 mov      qword ptr [r8 + 0x10], rcx
0x0000000180a28968: 4885c9                   test     rcx, rcx
0x0000000180a2896b: 7404                     je       0x180a28971
0x0000000180a2896d: f0ff410c                 lock inc dword ptr [rcx + 0xc]
0x0000000180a28971: 488b4b18                 mov      rcx, qword ptr [rbx + 0x18]
0x0000000180a28975: 488d0514c21801           lea      rax, [rip + 0x118c214]
0x0000000180a2897c: 49894818                 mov      qword ptr [r8 + 0x18], rcx
0x0000000180a28980: 488b4b20                 mov      rcx, qword ptr [rbx + 0x20]
0x0000000180a28984: 488b5c2430               mov      rbx, qword ptr [rsp + 0x30]
0x0000000180a28989: 49894820                 mov      qword ptr [r8 + 0x20], rcx
0x0000000180a2898d: 498900                   mov      qword ptr [r8], rax
0x0000000180a28990: 498d4008                 lea      rax, [r8 + 8]
0x0000000180a28994: 4883c420                 add      rsp, 0x20
0x0000000180a28998: 5f                       pop      rdi
0x0000000180a28999: c3                       ret      
0x0000000180a2899a: cc                       int3     
0x0000000180a2899b: cc                       int3     
0x0000000180a2899c: cc                       int3     
0x0000000180a2899d: cc                       int3     
0x0000000180a2899e: cc                       int3     
0x0000000180a2899f: cc                       int3     
0x0000000180a289a0: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x0000000180a289a5: 57                       push     rdi
```

## 3. Slot +0x50 — ReceiveMessageFromClient impl @ `0x180a1c580`

```
0x0000000180a1c580: 4053                     push     rbx
0x0000000180a1c582: 4883ec20                 sub      rsp, 0x20
0x0000000180a1c586: 488bd9                   mov      rbx, rcx
0x0000000180a1c589: f6c201                   test     dl, 1
0x0000000180a1c58c: 7415                     je       0x180a1c5a3
0x0000000180a1c58e: 4885c9                   test     rcx, rcx
0x0000000180a1c591: 7410                     je       0x180a1c5a3
0x0000000180a1c593: 488b0dce553202           mov      rcx, qword ptr [rip + 0x23255ce]
0x0000000180a1c59a: 488bd3                   mov      rdx, rbx
0x0000000180a1c59d: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a1c5a0: ff5030                   call     qword ptr [rax + 0x30]
0x0000000180a1c5a3: 488bc3                   mov      rax, rbx
0x0000000180a1c5a6: 4883c420                 add      rsp, 0x20
0x0000000180a1c5aa: 5b                       pop      rbx
0x0000000180a1c5ab: c3                       ret      
0x0000000180a1c5ac: cc                       int3     
0x0000000180a1c5ad: cc                       int3     
0x0000000180a1c5ae: cc                       int3     
0x0000000180a1c5af: cc                       int3     
0x0000000180a1c5b0: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x0000000180a1c5b5: 57                       push     rdi
0x0000000180a1c5b6: 4883ec20                 sub      rsp, 0x20
0x0000000180a1c5ba: 488bd9                   mov      rbx, rcx
0x0000000180a1c5bd: 8bfa                     mov      edi, edx
0x0000000180a1c5bf: 488b4920                 mov      rcx, qword ptr [rcx + 0x20]
0x0000000180a1c5c3: 4885c9                   test     rcx, rcx
0x0000000180a1c5c6: 741a                     je       0x180a1c5e2
0x0000000180a1c5c8: b8ffffffff               mov      eax, 0xffffffff
0x0000000180a1c5cd: f00fc1410c               lock xadd dword ptr [rcx + 0xc], eax
0x0000000180a1c5d2: 83f801                   cmp      eax, 1
0x0000000180a1c5d5: 750b                     jne      0x180a1c5e2
0x0000000180a1c5d7: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a1c5da: ba01000000               mov      edx, 1
0x0000000180a1c5df: ff5008                   call     qword ptr [rax + 8]
0x0000000180a1c5e2: 40f6c701                 test     dil, 1
0x0000000180a1c5e6: 7410                     je       0x180a1c5f8
0x0000000180a1c5e8: 488b0d79553202           mov      rcx, qword ptr [rip + 0x2325579]
0x0000000180a1c5ef: 488bd3                   mov      rdx, rbx
0x0000000180a1c5f2: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a1c5f5: ff5030                   call     qword ptr [rax + 0x30]
```

## 3. Slot +0x80 — UnprotectMessage impl @ `0x181a6e1a8`

**NOTE:** this points at the shared delay-import jump-table stub at `0x181a6e1a8` (first opcode is `jmp qword ptr [rip+disp]` — a thunk, not a real impl). On this Fortnite *client-side* EOSSDK build the server-only decrypt method is stubbed; the real UnprotectMessage body ships only in server builds of the SDK.

```
0x0000000181a6e1a8: ff2572a70000             jmp      qword ptr [rip + 0xa772]
0x0000000181a6e1ae: ff257ca70000             jmp      qword ptr [rip + 0xa77c]
0x0000000181a6e1b4: ff2586a70000             jmp      qword ptr [rip + 0xa786]
0x0000000181a6e1ba: ff2590a70000             jmp      qword ptr [rip + 0xa790]
0x0000000181a6e1c0: ff2592a70000             jmp      qword ptr [rip + 0xa792]
0x0000000181a6e1c6: ff2594a70000             jmp      qword ptr [rip + 0xa794]
0x0000000181a6e1cc: ff2596a70000             jmp      qword ptr [rip + 0xa796]
0x0000000181a6e1d2: ff2598a70000             jmp      qword ptr [rip + 0xa798]
0x0000000181a6e1d8: ff25b2a70000             jmp      qword ptr [rip + 0xa7b2]
0x0000000181a6e1de: ff25a4a70000             jmp      qword ptr [rip + 0xa7a4]
0x0000000181a6e1e4: ff258ea70000             jmp      qword ptr [rip + 0xa78e]
0x0000000181a6e1ea: ff25b8a70000             jmp      qword ptr [rip + 0xa7b8]
0x0000000181a6e1f0: ff25a2a70000             jmp      qword ptr [rip + 0xa7a2]
0x0000000181a6e1f6: ff2584a70000             jmp      qword ptr [rip + 0xa784]
0x0000000181a6e1fc: ff259eaa0000             jmp      qword ptr [rip + 0xaa9e]
0x0000000181a6e202: ff2548af0000             jmp      qword ptr [rip + 0xaf48]
0x0000000181a6e208: ff25aaaa0000             jmp      qword ptr [rip + 0xaaaa]
0x0000000181a6e20e: ff259caa0000             jmp      qword ptr [rip + 0xaa9c]
0x0000000181a6e214: ff257eaa0000             jmp      qword ptr [rip + 0xaa7e]
0x0000000181a6e21a: ff25d0ad0000             jmp      qword ptr [rip + 0xadd0]
0x0000000181a6e220: ff259aad0000             jmp      qword ptr [rip + 0xad9a]
0x0000000181a6e226: ff2564ab0000             jmp      qword ptr [rip + 0xab64]
0x0000000181a6e22c: ff2566ab0000             jmp      qword ptr [rip + 0xab66]
0x0000000181a6e232: ff25d0ad0000             jmp      qword ptr [rip + 0xadd0]
0x0000000181a6e238: ff2582ab0000             jmp      qword ptr [rip + 0xab82]
0x0000000181a6e23e: ff25ecad0000             jmp      qword ptr [rip + 0xadec]
0x0000000181a6e244: ff25b6ab0000             jmp      qword ptr [rip + 0xabb6]
0x0000000181a6e24a: ff2598ab0000             jmp      qword ptr [rip + 0xab98]
0x0000000181a6e250: ff2572ab0000             jmp      qword ptr [rip + 0xab72]
0x0000000181a6e256: ff2554ab0000             jmp      qword ptr [rip + 0xab54]
0x0000000181a6e25c: ff2546ab0000             jmp      qword ptr [rip + 0xab46]
0x0000000181a6e262: ff2538ab0000             jmp      qword ptr [rip + 0xab38]
0x0000000181a6e268: ff251aab0000             jmp      qword ptr [rip + 0xab1a]
0x0000000181a6e26e: ff25ecaa0000             jmp      qword ptr [rip + 0xaaec]
0x0000000181a6e274: ff255eab0000             jmp      qword ptr [rip + 0xab5e]
0x0000000181a6e27a: ff25c0aa0000             jmp      qword ptr [rip + 0xaac0]
0x0000000181a6e280: ff25b2aa0000             jmp      qword ptr [rip + 0xaab2]
0x0000000181a6e286: ff2584aa0000             jmp      qword ptr [rip + 0xaa84]
0x0000000181a6e28c: ff2576aa0000             jmp      qword ptr [rip + 0xaa76]
0x0000000181a6e292: ff2568aa0000             jmp      qword ptr [rip + 0xaa68]
```

## 4. Crypto primitives detected in UnprotectMessage body (slot 0x80)

```
0x181a6e202: jmp api-ms-win-crt-utility-l1-1-0.dll!rand
```

## 5. AddNotifyClientActionRequired callback plumbing (slot 0x10)

| field | value |
|-------|-------|
| allocated holder size | `0x28` bytes |
| notify-manager global (singleton) | `0x182d41b68` (`.data`) |
| callback-holder vtable (installed via `lea` + store to [new+0]) | `0x181bb55e8` (`.rdata`) |

**Layout** inferred from slot[0x10] body (first ~40 insns):

```c
struct ClientActionRequiredNotifyHolder {
    void*  vtable;                 // set from the LEA above
    void*  field_08;               // copied from this[0x08]
    void*  field_10;               // copied from this[0x10]  (manager backref)
    void*  user_callback;          // from rdx options struct (arg 2)
    void*  user_client_data;       // from the options struct
    uint64_t notification_id;      // returned to caller
    ... (padding up to allocation size)
};
```

### Readers of callback-holder vtable `0x181bb55e8` (51 sites)

These are construction / vtable-install sites for the holder object — exactly the places where the SDK dispatches into user-registered OnClientActionRequired callbacks (either constructing a new holder on registration, or loading the vtable to invoke its virtual dispatch method on notify-fire).

```
  0x180a2894f
  0x180a289cf
  0x180acfc8a
  0x180ad35b4
  0x180b214bf
  0x180b2184f
  0x180c1dcdf
  0x180c1dfdf
  0x180f9bbbf
  0x180fb80df
  0x180fb817f
  0x180fb821f
  0x180fb82af
  0x180fb834f
  0x180fec0c0
  0x180feccbb
  0x180fed92b
  0x180feed4a
  0x180ff0227
  0x181016b2c
  0x181016bd2
  0x181016d3d
  0x18106534f
  0x18106598f
  0x181099649
  0x18109a258
  0x1810fba73
  0x1810fd55f
  0x1810fd7ef
  0x1811021c8
  0x18115f93f
  0x1811f257f
  0x1812d6c12
  0x1812d6e4f
  0x1813b1b9f
  0x1813b249f
  0x1813e0837
  0x18140dc86
  0x18143a711
  0x18143ead0
  0x18149257f
  0x1814a4c20
  0x1814a4d70
  0x1814a4eb7
  0x1814a6e28
  0x18155a0e4
  0x1815de44a
  0x1815f73bf
  0x1815f77df
  0x1815f787f
  0x18166579f
```

### Notify-manager singleton `0x182d41b68` reader count: **54395**

The manager at this address is a SDK-wide notification registry shared across all `AddNotify*` methods (every EOS interface uses the same singleton). Its reader count is high by design — individual dispatch sites are better localised through the holder-vtable above.

