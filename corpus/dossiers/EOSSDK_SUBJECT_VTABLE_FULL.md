# EOSSDK notify-subject vtable 0x181bb4930 - full enumeration (Stage 66)

- DLL: `C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll`
- image base: `0x180000000`
- subject vtable VA: `0x181bb4930` (section `.rdata`)
- subject vtable file offset: `0x1bb2930`
- holder base vtable VA: `0x181bb55e8` (Stage 10/27/54)
- slot count: 128
- disasm window per slot: 0x40 bytes
- Stage-56 confirmed AddHolder slot: `0x260` (idx 76)

- slots targeting `.text`: **125 / 128**

## Full 128-slot table

| idx | offset | fn VA | sec | op type | semantic | disasm note |
|---|---|---|---|---|---|---|
| 0 | `0x0` | `0x1809f1010` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 1 | `0x8` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 2 | `0x10` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 3 | `0x18` | `0x1809f0fa0` | `.text` | `helper-call` | helper wrapper | direct call 0x181a6e1c0 |
| 4 | `0x20` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 5 | `0x28` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 6 | `0x30` | `0x180a28cf0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 7 | `0x38` | `0x180a2b490` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 8 | `0x40` | `0x180a1de50` | `.text` | `thunk` | tail-call thunk | tail-call jmp 0x180a14f90 |
| 9 | `0x48` | `0x1809db1d0` | `.text` | `stub-ret` | degenerate stub (ret) | bare ret |
| 10 | `0x50` | `0x180a30390` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 11 | `0x58` | `0x1809f0aa0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 12 | `0x60` | `0x1809dc3b0` | `.text` | `unknown` | unknown | xor |
| 13 | `0x68` | `0x1809db1d0` | `.text` | `stub-ret` | degenerate stub (ret) | bare ret |
| 14 | `0x70` | `0x1809db1d0` | `.text` | `stub-ret` | degenerate stub (ret) | bare ret |
| 15 | `0x78` | `0x1809dc3b0` | `.text` | `unknown` | unknown | xor |
| 16 | `0x80` | `0x1809dc3c0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 17 | `0x88` | `0x1809db1d0` | `.text` | `stub-ret` | degenerate stub (ret) | bare ret |
| 18 | `0x90` | `0x1809f0ab0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 19 | `0x98` | `0x180a126b0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 20 | `0xa0` | `0x180a12200` | `.text` | `destructor` | destructor / refcount | ref-count insn: lock inc dword ptr [rax + 8] |
| 21 | `0xa8` | `0x180a28d20` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 22 | `0xb0` | `0x1809dbeb0` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 23 | `0xb8` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 24 | `0xc0` | `0x180a28d00` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 25 | `0xc8` | `0x180a28cf0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 26 | `0xd0` | `0x180a2b4d0` | `.text` | `destructor` | destructor / refcount | ref-count insn: lock xadd dword ptr [rcx + 0xc], eax |
| 27 | `0xd8` | `0x180a16690` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 28 | `0xe0` | `0x180a30310` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 29 | `0xe8` | `0x180a25d20` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 30 | `0xf0` | `0x180a25d10` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 31 | `0xf8` | `0x1809dc3c0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 32 | `0x100` | `0x1809dc3c0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 33 | `0x108` | `0x1809dccd0` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 34 | `0x110` | `0x180a25de0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 35 | `0x118` | `0x180a25d70` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 36 | `0x120` | `0x180a25da0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 37 | `0x128` | `0x180a25d90` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 38 | `0x130` | `0x180a25d40` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 39 | `0x138` | `0x180a25d30` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 40 | `0x140` | `0x180a25d80` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 41 | `0x148` | `0x180a25dc0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 42 | `0x150` | `0x180a25d50` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 43 | `0x158` | `0x180a25db0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 44 | `0x160` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 45 | `0x168` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 46 | `0x170` | `0x180a28eb0` | `.text` | `fire` | FIRE (fanout via holder[0x18]) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 47 | `0x178` | `0x180a2b580` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 48 | `0x180` | `0x1809dc480` | `.text` | `destructor` | destructor / refcount | ref-count insn: lock xadd dword ptr [rcx + 0xc], eax |
| 49 | `0x188` | `0x1809dc330` | `.text` | `allocator` | allocator / arena new | size load + call |
| 50 | `0x190` | `0x1809dc3b0` | `.text` | `unknown` | unknown | xor |
| 51 | `0x198` | `0x1809db1d0` | `.text` | `stub-ret` | degenerate stub (ret) | bare ret |
| 52 | `0x1a0` | `0x1809db1d0` | `.text` | `stub-ret` | degenerate stub (ret) | bare ret |
| 53 | `0x1a8` | `0x1809dc3b0` | `.text` | `unknown` | unknown | xor |
| 54 | `0x1b0` | `0x1809dc3c0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 55 | `0x1b8` | `0x1809db1d0` | `.text` | `stub-ret` | degenerate stub (ret) | bare ret |
| 56 | `0x1c0` | `0x1809dc3d0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 57 | `0x1c8` | `0x1809dc3e0` | `.text` | `destructor` | destructor / refcount | ref-count insn: lock inc dword ptr [rbx + 0xc] |
| 58 | `0x1d0` | `0x1809dc3f0` | `.text` | `destructor` | destructor / refcount | ref-count insn: lock inc dword ptr [rbx + 0xc] |
| 59 | `0x1d8` | `0x180a30390` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 60 | `0x1e0` | `0x1809f0aa0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 61 | `0x1e8` | `0x1809dc3b0` | `.text` | `unknown` | unknown | xor |
| 62 | `0x1f0` | `0x1809db1d0` | `.text` | `stub-ret` | degenerate stub (ret) | bare ret |
| 63 | `0x1f8` | `0x1809db1d0` | `.text` | `stub-ret` | degenerate stub (ret) | bare ret |
| 64 | `0x200` | `0x1809dc3b0` | `.text` | `unknown` | unknown | xor |
| 65 | `0x208` | `0x1809dc3c0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 66 | `0x210` | `0x1809db1d0` | `.text` | `stub-ret` | degenerate stub (ret) | bare ret |
| 67 | `0x218` | `0x1809f0ae0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 68 | `0x220` | `0x180a126b0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 69 | `0x228` | `0x180a12200` | `.text` | `destructor` | destructor / refcount | ref-count insn: lock inc dword ptr [rax + 8] |
| 70 | `0x230` | `0x180a00050` | `.text` | `stub-zero` | degenerate stub (xor eax,eax; ret) | xor eax,eax; ret |
| 71 | `0x238` | `0x180a2d1b0` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 72 | `0x240` | `0x180a28eb0` | `.text` | `fire` | FIRE (fanout via holder[0x18]) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 73 | `0x248` | `0x180a2ee40` | `.text` | `removeholder` | RemoveHolder (Remove family) | [reg+0x30] dispatch (no holder vtable store) |
| 74 | `0x250` | `0x180a1de30` | `.text` | `thunk` | tail-call thunk | tail-call jmp 0x180a2db50 |
| 75 | `0x258` | `0x1809db1d0` | `.text` | `stub-ret` | degenerate stub (ret) | bare ret |
| 76 | `0x260` | `0x180a28920` | `.text` | `addholder` | AddHolder (Stage 56 confirmed, slot 0x260) | Stage-56 clone helper (slot 0x260) |
| 77 | `0x268` | `0x180a28d00` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 78 | `0x270` | `0x180a28eb0` | `.text` | `fire` | FIRE (fanout via holder[0x18]) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 79 | `0x278` | `0x180a2b620` | `.text` | `destructor` | destructor / refcount | ref-count insn: lock xadd dword ptr [rcx + 0xc], eax |
| 80 | `0x280` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 81 | `0x288` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 82 | `0x290` | `0x180a305b0` | `.text` | `fire` | FIRE (fanout via holder[0x18]) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 83 | `0x298` | `0x180a30a80` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 84 | `0x2a0` | `0x180a1c580` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 85 | `0x2a8` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 86 | `0x2b0` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 87 | `0x2b8` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 88 | `0x2c0` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 89 | `0x2c8` | `0x1809dbf80` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 90 | `0x2d0` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 91 | `0x2d8` | `0x180a19110` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 92 | `0x2e0` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 93 | `0x2e8` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 94 | `0x2f0` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 95 | `0x2f8` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 96 | `0x300` | `0x1809dbeb0` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 97 | `0x308` | `0x640025` | `?` | `non-text` | non-.text (?) | target in section ? |
| 98 | `0x310` | `0x0` | `null` | `null` | (null) | slot is zero |
| 99 | `0x318` | `0x180a28c70` | `.text` | `destructor` | destructor / refcount | ref-count insn: lock xadd dword ptr [rcx + 0xc], eax |
| 100 | `0x320` | `0x1809dbeb0` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 101 | `0x328` | `0x180a28ab0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 102 | `0x330` | `0x180a28d00` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 103 | `0x338` | `0x180a28cf0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 104 | `0x340` | `0x180a2b490` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 105 | `0x348` | `0x180a28ea0` | `.text` | `fire` | FIRE (fanout via holder[0x18]) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 106 | `0x350` | `0x1809dbeb0` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 107 | `0x358` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 108 | `0x360` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 109 | `0x368` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 110 | `0x370` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 111 | `0x378` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 112 | `0x380` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 113 | `0x388` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 114 | `0x390` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 115 | `0x398` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 116 | `0x3a0` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 117 | `0x3a8` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 118 | `0x3b0` | `0x1` | `?` | `non-text` | non-.text (?) | target in section ? |
| 119 | `0x3b8` | `0x180a2d1c0` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 120 | `0x3c0` | `0x1809dbeb0` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 121 | `0x3c8` | `0x181a6e1a8` | `.text` | `rtti` | RTTI / delay-import sled | jmp [rip+0xa772] -> import thunk 0x181a78920 |
| 122 | `0x3d0` | `0x180a2d1b0` | `.text` | `removeholder` | RemoveHolder (candidate, unpaired) | [reg+0x30] dispatch (no holder vtable store) |
| 123 | `0x3d8` | `0x180a305b0` | `.text` | `fire` | FIRE (fanout via holder[0x18]) | indirect call via [reg+0x18]: qword ptr [rax + 0x18] |
| 124 | `0x3e0` | `0x180a30b30` | `.text` | `clear` | Clear (teardown all holders) | loop + indirect call: qword ptr [rdx + rax*8] |
| 125 | `0x3e8` | `0x180a28bd0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 126 | `0x3f0` | `0x180a28bc0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |
| 127 | `0x3f8` | `0x1809db9b0` | `.text` | `memcpy-ish` | pure memory op | pure memory moves |

## Operation-type histogram

| op type | count |
|---|---|
| `memcpy-ish` | 36 |
| `rtti` | 30 |
| `removeholder` | 21 |
| `stub-ret` | 11 |
| `destructor` | 8 |
| `unknown` | 6 |
| `fire` | 6 |
| `thunk` | 2 |
| `non-text` | 2 |
| `helper-call` | 1 |
| `allocator` | 1 |
| `stub-zero` | 1 |
| `addholder` | 1 |
| `null` | 1 |
| `clear` | 1 |

## Add/Remove companion-slot pair map

Pairing rule: each `addholder` slot is paired with the closest `removeholder`/`destructor`/`helper-call` slot within +-4 indices.

| pair | Add slot (off / fn) | Remove slot (off / fn) | |Add-Remove| |
|---|---|---|---|
| # 76/ 73 | 0x260 / 0x180a28920 | 0x248 / 0x180a2ee40 | 3 |

## Stage-56 anchor

```
subject vtable @ 0x181bb4930
  [vtable+0x260]  (idx 76)  -> 0x180a28920
                   AddHolder (clone helper): allocates holder from arena,
                   stores holder base vtable 0x181bb55e8 into [holder+0]
```

## Relationship diagram: Subject -> List -> Holder -> Callback

```text
  Subject instance (one of 38 using this class)
    [+0x00] vtable  = 0x181bb4930   <-- this table (128 slots)
    [+0x??] list head / tail / size   (owned list of Holders)
    [+0x??] id_counter (next NotificationId)
    [+0x??] map(id -> Holder*)       (populated by AddHolder)

  vtable[0x260] AddHolder(subject, template)
      -> arena_alloc(0x28) via allocator-vtable[0x10]
      -> *(new_holder) = 0x181bb55e8  (holder base vtable)
      -> memcpy(new_holder, template, 0x28)
      -> link new_holder into subject.list
      -> return &new_holder[+8]  (user-visible NotificationId)

  vtable[??] RemoveHolder(subject, id)
      -> xor edx,edx; call [subject.vtable+0x30]  (map lookup)
      -> unlink + release holder back to arena

  vtable[??] FireAll(subject, event_args)
      -> for holder in subject.list:
             call qword ptr [holder+0x18]   (user callback trampoline)

  Holder entry layout (base vtable 0x181bb55e8)
    [+0x00] vtable       = 0x181bb55e8
    [+0x08] next/list ptr
    [+0x10] ClientData / user ptr
    [+0x18] callback fn pointer  <-- FIRE invokes [holder+0x18]
    [+0x20] secondary ctx
```

## Holder base vtable 0x181bb55e8 (first 16 slots)

| idx | offset | fn VA | section |
|---|---|---|---|
| 0 | `0x0` | `0x181a6e1a8` | `.text` |
| 1 | `0x8` | `0x180a28d00` | `.text` |
| 2 | `0x10` | `0x180a28eb0` | `.text` |
| 3 | `0x18` | `0x180a2b620` | `.text` |
| 4 | `0x20` | `0x181a6e1a8` | `.text` |
| 5 | `0x28` | `0x180a2d1b0` | `.text` |
| 6 | `0x30` | `0x180a28eb0` | `.text` |
| 7 | `0x38` | `0x180a35b20` | `.text` |
| 8 | `0x40` | `0x180a35fb8` | `.text` |
| 9 | `0x48` | `0x180a35f4c` | `.text` |
| 10 | `0x50` | `0x180a35ecc` | `.text` |
| 11 | `0x58` | `0x180a35d7c` | `.text` |
| 12 | `0x60` | `0x180a35fe4` | `.text` |
| 13 | `0x68` | `0x180a35fd8` | `.text` |
| 14 | `0x70` | `0x180a35c24` | `.text` |
| 15 | `0x78` | `0x180a35c24` | `.text` |

## Class signature

One-character per slot (A=AddHolder R=RemoveHolder F=Fire C=Clear g=getter s=setter a=alloc d=dtor T=rtti t=thunk z=xor-ret r=ret h=helper m=memcpy 0=null X=non-text ?=unknown):

```
[0x000] RTThTTmRtrRm?rr?mrmmdmRTmmdRRmmm
[0x100] mRmmmmmmmmmmTTFRda?rr?mrmddRm?rr
[0x200] ?mrmmdzRFRtrAmFdTTFRRTTTTRTmTTTT
[0x300] RX0dRmmmRFRTTTTTTTTTTTXRRTRFCmmm
```
