# EOSSDK notify-manager vtable 0x181cdf888 - full 64-slot enumeration (Stage 54)

- DLL: `C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll`
- image base: `0x180000000`
- vtable VA: `0x181cdf888` (section `.rdata`)
- file offset: `0x1cdd888`
- slot count: 64
- fire slot (from Stage 40): idx 4 (off 0x20) -> `0x180a305b0`

- slots targeting `.text`: **64 / 64**

## Full 64-slot table

| slot | off | fn VA | sec | op type | semantic label | disasm note |
|---|---|---|---|---|---|---|
| 0 | `0x0` | `0x181394550` | `.text` | `helper-call` | helper wrapper | direct call 0x181337220 |
| 1 | `0x8` | `0x1809dbeb0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 2 | `0x10` | `0x180a00050` | `.text` | `stub-zero` | degenerate stub | xor eax,eax; ret |
| 3 | `0x18` | `0x180a2d1b0` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock xadd qword ptr [rip + 0x2245f56], rdx |
| 4 | `0x20` | `0x180a305b0` | `.text` | `fire` | FIRE (fanout holder[0x18] dispatch) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 5 | `0x28` | `0x1813bf0e0` | `.text` | `helper-call` | helper wrapper | direct call 0x181396180 |
| 6 | `0x30` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 7 | `0x38` | `0x180a2d1b0` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock xadd qword ptr [rip + 0x2245f56], rdx |
| 8 | `0x40` | `0x180a305b0` | `.text` | `fire` | FIRE (fanout holder[0x18] dispatch) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 9 | `0x48` | `0x1813bf0e0` | `.text` | `helper-call` | helper wrapper | direct call 0x181396180 |
| 10 | `0x50` | `0x1813b7a00` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock inc dword ptr [rax + 0xc] |
| 11 | `0x58` | `0x180a28d00` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 12 | `0x60` | `0x180a305b0` | `.text` | `fire` | FIRE (fanout holder[0x18] dispatch) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 13 | `0x68` | `0x1813b8a70` | `.text` | `helper-call` | helper wrapper | direct call 0x1813921e0 |
| 14 | `0x70` | `0x181394670` | `.text` | `helper-call` | helper wrapper | direct call 0x18132abd0 |
| 15 | `0x78` | `0x1809dbeb0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 16 | `0x80` | `0x181394630` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 17 | `0x88` | `0x1809dbeb0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 18 | `0x90` | `0x1813c48a0` | `.text` | `thunk` | tail-call thunk | tail-call jmp 0x1813c49f0 |
| 19 | `0x98` | `0x180a28bc0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 20 | `0xa0` | `0x1813b1cc0` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock inc dword ptr [rax + 0xc] |
| 21 | `0xa8` | `0x180a28d00` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 22 | `0xb0` | `0x180a28eb0` | `.text` | `fire` | FIRE (fanout holder[0x18] dispatch) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 23 | `0xb8` | `0x1813b7170` | `.text` | `helper-call` | helper wrapper | direct call 0x181378280 |
| 24 | `0xc0` | `0x1813c36e0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 25 | `0xc8` | `0x180a2d1b0` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock xadd qword ptr [rip + 0x2245f56], rdx |
| 26 | `0xd0` | `0x180a305b0` | `.text` | `fire` | FIRE (fanout holder[0x18] dispatch) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 27 | `0xd8` | `0x18132d390` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 28 | `0xe0` | `0x181396890` | `.text` | `remove-notify` | RemoveNotify (unlabelled) | zero-write + call 0x1813d5280 |
| 29 | `0xe8` | `0x1809dbeb0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 30 | `0xf0` | `0x180a1c580` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock xadd dword ptr [rcx + 0xc], eax |
| 31 | `0xf8` | `0x1810093b0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 32 | `0x100` | `0x1813945b0` | `.text` | `helper-call` | helper wrapper | direct call 0x18130e8f0 |
| 33 | `0x108` | `0x1809dbeb0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 34 | `0x110` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 35 | `0x118` | `0x180a2d1b0` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock xadd qword ptr [rip + 0x2245f56], rdx |
| 36 | `0x120` | `0x180a28eb0` | `.text` | `fire` | FIRE (fanout holder[0x18] dispatch) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 37 | `0x128` | `0x1813b71c0` | `.text` | `helper-call` | helper wrapper | direct call 0x1813751b0 |
| 38 | `0x130` | `0x1813b1c00` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 39 | `0x138` | `0x180a2d1b0` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock xadd qword ptr [rip + 0x2245f56], rdx |
| 40 | `0x140` | `0x180a28eb0` | `.text` | `fire` | FIRE (fanout holder[0x18] dispatch) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 41 | `0x148` | `0x1813b71c0` | `.text` | `helper-call` | helper wrapper | direct call 0x1813751b0 |
| 42 | `0x150` | `0x181394460` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 43 | `0x158` | `0x1809dbeb0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 44 | `0x160` | `0x1813b1f60` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 45 | `0x168` | `0x180a2d1b0` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock xadd qword ptr [rip + 0x2245f56], rdx |
| 46 | `0x170` | `0x180a305b0` | `.text` | `fire` | FIRE (fanout holder[0x18] dispatch) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 47 | `0x178` | `0x1813b7050` | `.text` | `helper-call` | helper wrapper | direct call 0x181379080 |
| 48 | `0x180` | `0x180a00050` | `.text` | `stub-zero` | degenerate stub | xor eax,eax; ret |
| 49 | `0x188` | `0x180a28d00` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 50 | `0x190` | `0x180a28cf0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 51 | `0x198` | `0x180bb3fc0` | `.text` | `helper-call` | helper wrapper | direct call 0x180bb4000 |
| 52 | `0x1a0` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 53 | `0x1a8` | `0x180a28d00` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 54 | `0x1b0` | `0x180a28eb0` | `.text` | `fire` | FIRE (fanout holder[0x18] dispatch) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 55 | `0x1b8` | `0x1813b70f0` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock xadd dword ptr [rcx + 0xc], eax |
| 56 | `0x1c0` | `0x1813b1340` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 57 | `0x1c8` | `0x180a2d1b0` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock xadd qword ptr [rip + 0x2245f56], rdx |
| 58 | `0x1d0` | `0x180a305b0` | `.text` | `fire` | FIRE (fanout holder[0x18] dispatch) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 59 | `0x1d8` | `0x180c2b650` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 60 | `0x1e0` | `0x1813b2470` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock inc dword ptr [rcx + 0xc] |
| 61 | `0x1e8` | `0x180a28d00` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 62 | `0x1f0` | `0x180a28eb0` | `.text` | `fire` | FIRE (fanout holder[0x18] dispatch) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 63 | `0x1f8` | `0x180a2b620` | `.text` | `destructor` | holder destructor / refcount dec | ref-count insn: lock xadd dword ptr [rcx + 0xc], eax |

## Operation-type histogram

| op type | count |
|---|---|
| `memcpy-ish` | 22 |
| `destructor` | 13 |
| `helper-call` | 11 |
| `fire` | 11 |
| `rtti` | 3 |
| `stub-zero` | 2 |
| `thunk` | 1 |
| `remove-notify` | 1 |

- most common: `memcpy-ish` (22)

## Cross-reference to Stage 13 AddNotify / RemoveNotify exports

Pairings assigned in slot order to `add-notify` / `remove-notify`-typed slots:

| pair idx | AddNotify export | RemoveNotify export |
|---|---|---|
| 0 | `EOS_AntiCheatClient_AddNotifyMessageToServer` | `EOS_AntiCheatClient_RemoveNotifyMessageToServer` |
| 1 | `EOS_AntiCheatClient_AddNotifyMessageToPeer` | `EOS_AntiCheatClient_RemoveNotifyMessageToPeer` |
| 2 | `EOS_AntiCheatClient_AddNotifyPeerActionRequired` | `EOS_AntiCheatClient_RemoveNotifyPeerActionRequired` |
| 3 | `EOS_AntiCheatClient_AddNotifyPeerAuthStatusChanged` | `EOS_AntiCheatClient_RemoveNotifyPeerAuthStatusChanged` |
| 4 | `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` | `EOS_AntiCheatClient_RemoveNotifyClientIntegrityViolated` |
| 5 | `EOS_AntiCheatServer_AddNotifyMessageToClient` | `EOS_AntiCheatServer_RemoveNotifyMessageToClient` |
| 6 | `EOS_AntiCheatServer_AddNotifyClientActionRequired` | `EOS_AntiCheatServer_RemoveNotifyClientActionRequired` |
| 7 | `EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged` | `EOS_AntiCheatServer_RemoveNotifyClientAuthStatusChanged` |

## Dispatch flow (confirmed)

```
singleton @ 0x182d1c9e8
   vtable  @ 0x181cdf888  (this table)
   call [vtable+0x20] -> FIRE fn 0x180a305b0
     for (holder in list) call qword ptr [holder+0x18]
```
