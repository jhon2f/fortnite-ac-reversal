# EOSSDK Server Log* — Implementation Carve

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll` (47839632 bytes)
- ImageBase: `0x180000000`
- Server interface vtable: `0x181bb4b80`
- Impl-class vtable:       `0x181bb4930`
- Purecall thunk:          `0x181a6e1a8` (`VCRUNTIME140!_purecall`)

## 1. Vtable slot resolution

| method | server_off | impl_off | slot_va | impl_va | section | status |
| --- | --- | --- | --- | --- | --- | --- |
| LogEvent | 0x90 | 0x2e0 | 0x181bb4c10 | 0x181a6e1a8 | .text | stubbed (purecall) |
| LogGameRoundStart | 0x98 | 0x2e8 | 0x181bb4c18 | 0x181a6e1a8 | .text | stubbed (purecall) |
| LogGameRoundEnd | 0xa0 | 0x2f0 | 0x181bb4c20 | 0x181a6e1a8 | .text | stubbed (purecall) |
| LogPlayerSpawn | 0xa8 | 0x2f8 | 0x181bb4c28 | 0x181a6e1a8 | .text | stubbed (purecall) |
| LogPlayerDespawn | 0xb0 | 0x300 | 0x181bb4c30 | 0x1809dbeb0 | .text | stubbed-as-dtor (scalar deleting destructor placeholder) |
| LogPlayerRevive | 0xb8 | 0x308 | 0x181bb4c38 | 0x640025 | ? | invalid (read error / holes in vtable) |
| LogPlayerTick | 0xc0 | 0x310 | 0x181bb4c40 | 0x0 | ? | invalid (read error / holes in vtable) |
| LogPlayerUseWeapon | 0xc8 | 0x318 | 0x181bb4c48 | 0x180a28c70 | .text | stubbed-as-release (refcount release helper placeholder) |
| LogPlayerUseAbility | 0xd0 | 0x320 | 0x181bb4c50 | 0x1809dbeb0 | .text | stubbed-as-dtor (scalar deleting destructor placeholder) |
| LogPlayerTakeDamage | 0xd8 | 0x328 | 0x181bb4c58 | 0x180a28ab0 | .text | stubbed-as-holder (callback-holder copy / vtable-install template) |

- total log slots: **10**
- really implemented (non-stub body): **0**
- stubbed (purecall or dtor/release placeholder or unreadable): **8**

Note: on this Fortnite *client* build, the AntiCheatServer vtable at `0x181bb4b80` is only populated for the subset of the interface that the client-side SDK actually needs. The `LogEvent`/`LogGameRoundStart`/`LogGameRoundEnd`/`LogPlayerSpawn` slots are explicitly bound to `_purecall`. Slots beyond `LogPlayerSpawn` (`0xa8`) alias into adjacent destructor/release-helper vtables in `.rdata`, so when the `EOS_AntiCheatServer_LogPlayer{Despawn,Revive,Tick,UseWeapon,UseAbility,TakeDamage}` export thunks fetch `[rax+slot]`, they land on destructor-template functions rather than real log implementations. The net effect is identical to a purecall stub: the call is a no-op or crash on a client build.

## 2. Per-slot body disassembly (first 0x200 bytes)

### LogPlayerDespawn  @  `0x1809dbeb0`  (server slot +0xb0, impl slot +0x300)  [classified: **scalar_dtor**]

```
0x00000001809dbeb0: 4053                     push     rbx
0x00000001809dbeb2: 4883ec20                 sub      rsp, 0x20
0x00000001809dbeb6: 488d056b8d1d01           lea      rax, [rip + 0x11d8d6b]
0x00000001809dbebd: 488bd9                   mov      rbx, rcx
0x00000001809dbec0: 488901                   mov      qword ptr [rcx], rax
0x00000001809dbec3: f6c201                   test     dl, 1
0x00000001809dbec6: 7410                     je       0x1809dbed8
0x00000001809dbec8: 488b0d995c3602           mov      rcx, qword ptr [rip + 0x2365c99]
0x00000001809dbecf: 488bd3                   mov      rdx, rbx
0x00000001809dbed2: 488b01                   mov      rax, qword ptr [rcx]
0x00000001809dbed5: ff5030                   call     qword ptr [rax + 0x30]
0x00000001809dbed8: 488bc3                   mov      rax, rbx
0x00000001809dbedb: 4883c420                 add      rsp, 0x20
0x00000001809dbedf: 5b                       pop      rbx
0x00000001809dbee0: c3                       ret      
0x00000001809dbee1: cc                       int3     
0x00000001809dbee2: cc                       int3     
0x00000001809dbee3: cc                       int3     
0x00000001809dbee4: cc                       int3     
0x00000001809dbee5: cc                       int3     
0x00000001809dbee6: cc                       int3     
0x00000001809dbee7: cc                       int3     
0x00000001809dbee8: cc                       int3     
0x00000001809dbee9: cc                       int3     
0x00000001809dbeea: cc                       int3     
0x00000001809dbeeb: cc                       int3     
0x00000001809dbeec: cc                       int3     
0x00000001809dbeed: cc                       int3     
0x00000001809dbeee: cc                       int3     
0x00000001809dbeef: cc                       int3     
0x00000001809dbef0: 48894c2408               mov      qword ptr [rsp + 8], rcx
0x00000001809dbef5: 4889542410               mov      qword ptr [rsp + 0x10], rdx
0x00000001809dbefa: 4c89442418               mov      qword ptr [rsp + 0x18], r8
0x00000001809dbeff: 4c894c2420               mov      qword ptr [rsp + 0x20], r9
0x00000001809dbf04: c3                       ret      
0x00000001809dbf05: cc                       int3     
0x00000001809dbf06: cc                       int3     
0x00000001809dbf07: cc                       int3     
0x00000001809dbf08: cc                       int3     
0x00000001809dbf09: cc                       int3     
0x00000001809dbf0a: cc                       int3     
0x00000001809dbf0b: cc                       int3     
0x00000001809dbf0c: cc                       int3     
0x00000001809dbf0d: cc                       int3     
0x00000001809dbf0e: cc                       int3     
0x00000001809dbf0f: cc                       int3     
0x00000001809dbf10: 4883ec38                 sub      rsp, 0x38
0x00000001809dbf14: 488d4c2420               lea      rcx, [rsp + 0x20]
0x00000001809dbf19: e812f3ffff               call     0x1809db230
0x00000001809dbf1e: 488bc8                   mov      rcx, rax
0x00000001809dbf21: e87af2ffff               call     0x1809db1a0
0x00000001809dbf26: cc                       int3     
0x00000001809dbf27: cc                       int3     
0x00000001809dbf28: cc                       int3     
0x00000001809dbf29: cc                       int3     
0x00000001809dbf2a: cc                       int3     
0x00000001809dbf2b: cc                       int3     
0x00000001809dbf2c: cc                       int3     
0x00000001809dbf2d: cc                       int3     
0x00000001809dbf2e: cc                       int3     
```

_No qword-ptr options-struct field reads detected (method may be a trivial forwarder or inline wrapper)._

**Internal calls:**

| call_va | target_va | insn |
| --- | --- | --- |
| 0x1809dbed5 | ? | `call qword ptr [rax + 0x30]` |

ret @ 0x1809dbee0

### LogPlayerUseWeapon  @  `0x180a28c70`  (server slot +0xc8, impl slot +0x318)  [classified: **refcount_release**]

```
0x0000000180a28c70: 488b4918                 mov      rcx, qword ptr [rcx + 0x18]
0x0000000180a28c74: 4885c9                   test     rcx, rcx
0x0000000180a28c77: 741b                     je       0x180a28c94
0x0000000180a28c79: b8ffffffff               mov      eax, 0xffffffff
0x0000000180a28c7e: f00fc1410c               lock xadd dword ptr [rcx + 0xc], eax
0x0000000180a28c83: 83f801                   cmp      eax, 1
0x0000000180a28c86: 750c                     jne      0x180a28c94
0x0000000180a28c88: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a28c8b: ba01000000               mov      edx, 1
0x0000000180a28c90: 48ff6008                 jmp      qword ptr [rax + 8]
0x0000000180a28c94: c3                       ret      
0x0000000180a28c95: cc                       int3     
0x0000000180a28c96: cc                       int3     
0x0000000180a28c97: cc                       int3     
0x0000000180a28c98: cc                       int3     
0x0000000180a28c99: cc                       int3     
0x0000000180a28c9a: cc                       int3     
0x0000000180a28c9b: cc                       int3     
0x0000000180a28c9c: cc                       int3     
0x0000000180a28c9d: cc                       int3     
0x0000000180a28c9e: cc                       int3     
0x0000000180a28c9f: cc                       int3     
0x0000000180a28ca0: 4053                     push     rbx
0x0000000180a28ca2: 4883ec20                 sub      rsp, 0x20
0x0000000180a28ca6: 488d0503be1801           lea      rax, [rip + 0x118be03]
0x0000000180a28cad: 488bd9                   mov      rbx, rcx
0x0000000180a28cb0: 48894110                 mov      qword ptr [rcx + 0x10], rax
0x0000000180a28cb4: 488b4930                 mov      rcx, qword ptr [rcx + 0x30]
0x0000000180a28cb8: 4885c9                   test     rcx, rcx
0x0000000180a28cbb: 741a                     je       0x180a28cd7
0x0000000180a28cbd: b8ffffffff               mov      eax, 0xffffffff
0x0000000180a28cc2: f00fc1410c               lock xadd dword ptr [rcx + 0xc], eax
0x0000000180a28cc7: 83f801                   cmp      eax, 1
0x0000000180a28cca: 750b                     jne      0x180a28cd7
0x0000000180a28ccc: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a28ccf: ba01000000               mov      edx, 1
0x0000000180a28cd4: ff5008                   call     qword ptr [rax + 8]
0x0000000180a28cd7: 488d4b18                 lea      rcx, [rbx + 0x18]
0x0000000180a28cdb: 4883c420                 add      rsp, 0x20
0x0000000180a28cdf: 5b                       pop      rbx
0x0000000180a28ce0: e94bc7feff               jmp      0x180a15430
0x0000000180a28ce5: cc                       int3     
0x0000000180a28ce6: cc                       int3     
0x0000000180a28ce7: cc                       int3     
0x0000000180a28ce8: cc                       int3     
0x0000000180a28ce9: cc                       int3     
0x0000000180a28cea: cc                       int3     
0x0000000180a28ceb: cc                       int3     
0x0000000180a28cec: cc                       int3     
0x0000000180a28ced: cc                       int3     
0x0000000180a28cee: cc                       int3     
0x0000000180a28cef: cc                       int3     
0x0000000180a28cf0: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a28cf3: 33d2                     xor      edx, edx
0x0000000180a28cf5: 48ff6018                 jmp      qword ptr [rax + 0x18]
0x0000000180a28cf9: cc                       int3     
0x0000000180a28cfa: cc                       int3     
0x0000000180a28cfb: cc                       int3     
0x0000000180a28cfc: cc                       int3     
0x0000000180a28cfd: cc                       int3     
```

_No qword-ptr options-struct field reads detected (method may be a trivial forwarder or inline wrapper)._

ret @ 0x180a28c94

### LogPlayerUseAbility  @  `0x1809dbeb0`  (server slot +0xd0, impl slot +0x320)  [classified: **scalar_dtor**]

```
0x00000001809dbeb0: 4053                     push     rbx
0x00000001809dbeb2: 4883ec20                 sub      rsp, 0x20
0x00000001809dbeb6: 488d056b8d1d01           lea      rax, [rip + 0x11d8d6b]
0x00000001809dbebd: 488bd9                   mov      rbx, rcx
0x00000001809dbec0: 488901                   mov      qword ptr [rcx], rax
0x00000001809dbec3: f6c201                   test     dl, 1
0x00000001809dbec6: 7410                     je       0x1809dbed8
0x00000001809dbec8: 488b0d995c3602           mov      rcx, qword ptr [rip + 0x2365c99]
0x00000001809dbecf: 488bd3                   mov      rdx, rbx
0x00000001809dbed2: 488b01                   mov      rax, qword ptr [rcx]
0x00000001809dbed5: ff5030                   call     qword ptr [rax + 0x30]
0x00000001809dbed8: 488bc3                   mov      rax, rbx
0x00000001809dbedb: 4883c420                 add      rsp, 0x20
0x00000001809dbedf: 5b                       pop      rbx
0x00000001809dbee0: c3                       ret      
0x00000001809dbee1: cc                       int3     
0x00000001809dbee2: cc                       int3     
0x00000001809dbee3: cc                       int3     
0x00000001809dbee4: cc                       int3     
0x00000001809dbee5: cc                       int3     
0x00000001809dbee6: cc                       int3     
0x00000001809dbee7: cc                       int3     
0x00000001809dbee8: cc                       int3     
0x00000001809dbee9: cc                       int3     
0x00000001809dbeea: cc                       int3     
0x00000001809dbeeb: cc                       int3     
0x00000001809dbeec: cc                       int3     
0x00000001809dbeed: cc                       int3     
0x00000001809dbeee: cc                       int3     
0x00000001809dbeef: cc                       int3     
0x00000001809dbef0: 48894c2408               mov      qword ptr [rsp + 8], rcx
0x00000001809dbef5: 4889542410               mov      qword ptr [rsp + 0x10], rdx
0x00000001809dbefa: 4c89442418               mov      qword ptr [rsp + 0x18], r8
0x00000001809dbeff: 4c894c2420               mov      qword ptr [rsp + 0x20], r9
0x00000001809dbf04: c3                       ret      
0x00000001809dbf05: cc                       int3     
0x00000001809dbf06: cc                       int3     
0x00000001809dbf07: cc                       int3     
0x00000001809dbf08: cc                       int3     
0x00000001809dbf09: cc                       int3     
0x00000001809dbf0a: cc                       int3     
0x00000001809dbf0b: cc                       int3     
0x00000001809dbf0c: cc                       int3     
0x00000001809dbf0d: cc                       int3     
0x00000001809dbf0e: cc                       int3     
0x00000001809dbf0f: cc                       int3     
0x00000001809dbf10: 4883ec38                 sub      rsp, 0x38
0x00000001809dbf14: 488d4c2420               lea      rcx, [rsp + 0x20]
0x00000001809dbf19: e812f3ffff               call     0x1809db230
0x00000001809dbf1e: 488bc8                   mov      rcx, rax
0x00000001809dbf21: e87af2ffff               call     0x1809db1a0
0x00000001809dbf26: cc                       int3     
0x00000001809dbf27: cc                       int3     
0x00000001809dbf28: cc                       int3     
0x00000001809dbf29: cc                       int3     
0x00000001809dbf2a: cc                       int3     
0x00000001809dbf2b: cc                       int3     
0x00000001809dbf2c: cc                       int3     
0x00000001809dbf2d: cc                       int3     
0x00000001809dbf2e: cc                       int3     
```

_No qword-ptr options-struct field reads detected (method may be a trivial forwarder or inline wrapper)._

**Internal calls:**

| call_va | target_va | insn |
| --- | --- | --- |
| 0x1809dbed5 | ? | `call qword ptr [rax + 0x30]` |

ret @ 0x1809dbee0

### LogPlayerTakeDamage  @  `0x180a28ab0`  (server slot +0xd8, impl slot +0x328)  [classified: **holder_install**]

```
0x0000000180a28ab0: 488d0599cd1801           lea      rax, [rip + 0x118cd99]
0x0000000180a28ab7: 48894210                 mov      qword ptr [rdx + 0x10], rax
0x0000000180a28abb: 488d4218                 lea      rax, [rdx + 0x18]
0x0000000180a28abf: 0f104108                 movups   xmm0, xmmword ptr [rcx + 8]
0x0000000180a28ac3: 488d0d8ec11801           lea      rcx, [rip + 0x118c18e]
0x0000000180a28aca: 48894a10                 mov      qword ptr [rdx + 0x10], rcx
0x0000000180a28ace: 0f1100                   movups   xmmword ptr [rax], xmm0
0x0000000180a28ad1: c3                       ret      
0x0000000180a28ad2: cc                       int3     
0x0000000180a28ad3: cc                       int3     
0x0000000180a28ad4: cc                       int3     
0x0000000180a28ad5: cc                       int3     
0x0000000180a28ad6: cc                       int3     
0x0000000180a28ad7: cc                       int3     
0x0000000180a28ad8: cc                       int3     
0x0000000180a28ad9: cc                       int3     
0x0000000180a28ada: cc                       int3     
0x0000000180a28adb: cc                       int3     
0x0000000180a28adc: cc                       int3     
0x0000000180a28add: cc                       int3     
0x0000000180a28ade: cc                       int3     
0x0000000180a28adf: cc                       int3     
0x0000000180a28ae0: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x0000000180a28ae5: 57                       push     rdi
0x0000000180a28ae6: 4883ec20                 sub      rsp, 0x20
0x0000000180a28aea: 488bd9                   mov      rbx, rcx
0x0000000180a28aed: 488bfa                   mov      rdi, rdx
0x0000000180a28af0: 488b0d71903102           mov      rcx, qword ptr [rip + 0x2319071]
0x0000000180a28af7: ba38000000               mov      edx, 0x38
0x0000000180a28afc: 41b808000000             mov      r8d, 8
0x0000000180a28b02: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a28b05: ff5010                   call     qword ptr [rax + 0x10]
0x0000000180a28b08: 4c8bc0                   mov      r8, rax
0x0000000180a28b0b: 488907                   mov      qword ptr [rdi], rax
0x0000000180a28b0e: 488d05cbda1801           lea      rax, [rip + 0x118dacb]
0x0000000180a28b15: 498900                   mov      qword ptr [r8], rax
0x0000000180a28b18: 488b4308                 mov      rax, qword ptr [rbx + 8]
0x0000000180a28b1c: 49894008                 mov      qword ptr [r8 + 8], rax
0x0000000180a28b20: 488b4310                 mov      rax, qword ptr [rbx + 0x10]
0x0000000180a28b24: 49894010                 mov      qword ptr [r8 + 0x10], rax
0x0000000180a28b28: 4885c0                   test     rax, rax
0x0000000180a28b2b: 7404                     je       0x180a28b31
0x0000000180a28b2d: f0ff400c                 lock inc dword ptr [rax + 0xc]
0x0000000180a28b31: 8b4318                   mov      eax, dword ptr [rbx + 0x18]
0x0000000180a28b34: 41894018                 mov      dword ptr [r8 + 0x18], eax
0x0000000180a28b38: 488b4320                 mov      rax, qword ptr [rbx + 0x20]
0x0000000180a28b3c: 49894020                 mov      qword ptr [r8 + 0x20], rax
0x0000000180a28b40: 488b4b28                 mov      rcx, qword ptr [rbx + 0x28]
0x0000000180a28b44: 49894828                 mov      qword ptr [r8 + 0x28], rcx
0x0000000180a28b48: 4885c9                   test     rcx, rcx
0x0000000180a28b4b: 7403                     je       0x180a28b50
0x0000000180a28b4d: ff4108                   inc      dword ptr [rcx + 8]
0x0000000180a28b50: 0fb64b30                 movzx    ecx, byte ptr [rbx + 0x30]
0x0000000180a28b54: 488d05fdd11801           lea      rax, [rip + 0x118d1fd]
0x0000000180a28b5b: 41884830                 mov      byte ptr [r8 + 0x30], cl
0x0000000180a28b5f: 8b4b34                   mov      ecx, dword ptr [rbx + 0x34]
0x0000000180a28b62: 488b5c2430               mov      rbx, qword ptr [rsp + 0x30]
0x0000000180a28b67: 41894834                 mov      dword ptr [r8 + 0x34], ecx
0x0000000180a28b6b: 498900                   mov      qword ptr [r8], rax
0x0000000180a28b6e: 498d4008                 lea      rax, [r8 + 8]
```

_No qword-ptr options-struct field reads detected (method may be a trivial forwarder or inline wrapper)._

ret @ 0x180a28ad1

## 3. Recovered log-event options struct layout

Fields observed across all implemented methods (ordered by offset):

| field_off | touched_by_n_methods |
| --- | --- |

- unique field offsets recovered: **0**

## 4. Internal / log-subsystem dispatchers

| target_va | called_from_n_methods | methods |
| --- | --- | --- |

No convergent internal target across implemented log methods.

## 5. Client-side log exports

_No `EOS_AntiCheatClient_*Log*` export exists on this build._ Server-side logging is the only public surface for log events; client builds funnel log-like observations through peer/anti-cheat messages (ReceiveMessageFromServer / ProtectMessage) rather than a dedicated Log vtable slot.

## 6. Server-side C-API thunks (public exports)

These are the exported entry points; each is a `call-return` thunk that loads the interface vtable and tail-calls `[rax + slot]`. On this client-only build, four of them land on `_purecall` and six on real impls.

| export | thunk_va | slot_off | status |
| --- | --- | --- | --- |
| `EOS_AntiCheatServer_LogEvent` | 0x180e75f70 | 0x90 | stubbed |
| `EOS_AntiCheatServer_LogGameRoundStart` | 0x180e75fe0 | 0x98 | stubbed |
| `EOS_AntiCheatServer_LogGameRoundEnd` | 0x180e76050 | 0xa0 | stubbed |
| `EOS_AntiCheatServer_LogPlayerSpawn` | 0x180e760c0 | 0xa8 | stubbed |
| `EOS_AntiCheatServer_LogPlayerDespawn` | 0x180e76130 | 0xb0 | implemented |
| `EOS_AntiCheatServer_LogPlayerRevive` | 0x180e761a0 | 0xb8 | invalid |
| `EOS_AntiCheatServer_LogPlayerTick` | 0x180e76210 | 0xc0 | invalid |
| `EOS_AntiCheatServer_LogPlayerUseWeapon` | 0x180e76280 | 0xc8 | implemented |
| `EOS_AntiCheatServer_LogPlayerUseAbility` | 0x180e762f0 | 0xd0 | implemented |
| `EOS_AntiCheatServer_LogPlayerTakeDamage` | 0x180e76360 | 0xd8 | implemented |
