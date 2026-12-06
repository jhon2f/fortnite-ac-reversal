# EOSSDK OnClientActionRequired holder-vtable reader fanout

- source DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- image base: `0x180000000`
- holder vtable VA: `0x181bb55e8` (expected .rdata)
- reader sites found: **51**

## 1. Classification summary

| class        | count |
|--------------|-------|
| CONSTRUCTOR | 51 |
| DISPATCHER  | 0 |
| DEBUG       | 0 |
| OTHER       | 0 |

## 2. Per-site table

| site VA | load | reg | class | slot / detail |
|---------|------|-----|-------|---------------|
| `0x180a2894f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x180a289cf` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x180acfc8a` | lea32 | rcx | CONSTRUCTOR | mov [rax+0x0], rcx |
| `0x180ad35b4` | lea32 | rcx | CONSTRUCTOR | mov [rax+0x0], rcx |
| `0x180b214bf` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x180b2184f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x180c1dcdf` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x180c1dfdf` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x180f9bbbf` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x180fb80df` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x180fb817f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x180fb821f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x180fb82af` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x180fb834f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x180fec0c0` | lea32 | rcx | CONSTRUCTOR | mov [rax+0x0], rcx |
| `0x180feccbb` | lea32 | rcx | CONSTRUCTOR | mov [rax+0x0], rcx |
| `0x180fed92b` | lea32 | rcx | CONSTRUCTOR | mov [rax+0x0], rcx |
| `0x180feed4a` | lea32 | rcx | CONSTRUCTOR | mov [rax+0x0], rcx |
| `0x180ff0227` | lea32 | rcx | CONSTRUCTOR | mov [rax+0x0], rcx |
| `0x181016b2c` | lea32 | rax | CONSTRUCTOR | mov [rdx+0x0], rax |
| `0x181016bd2` | lea32 | rax | CONSTRUCTOR | mov [rcx+0x0], rax |
| `0x181016d3d` | lea32 | rax | CONSTRUCTOR | mov [rdx+0x0], rax |
| `0x18106534f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x18106598f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x181099649` | lea32 | rcx | CONSTRUCTOR | mov [rax+0x0], rcx |
| `0x18109a258` | lea32 | rcx | CONSTRUCTOR | mov [rax+0x0], rcx |
| `0x1810fba73` | lea32 | rax | CONSTRUCTOR | mov [rcx+0x0], rax |
| `0x1810fd55f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x1810fd7ef` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x1811021c8` | lea32 | rax | CONSTRUCTOR | mov [rdx+0x0], rax |
| `0x18115f93f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x1811f257f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x1812d6c12` | lea32 | rax | CONSTRUCTOR | mov [rcx+0x0], rax |
| `0x1812d6e4f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x1813b1b9f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x1813b249f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x1813e0837` | lea32 | rcx | CONSTRUCTOR | mov [rax+0x0], rcx |
| `0x18140dc86` | lea32 | rcx | CONSTRUCTOR | mov [rax+0x0], rcx |
| `0x18143a711` | lea32 | rax | CONSTRUCTOR | mov [rcx+0x0], rax |
| `0x18143ead0` | lea32 | rcx | CONSTRUCTOR | mov [rax+0x0], rcx |
| `0x18149257f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x1814a4c20` | lea32 | rax | CONSTRUCTOR | mov [rcx+0x0], rax |
| `0x1814a4d70` | lea32 | rax | CONSTRUCTOR | mov [rcx+0x0], rax |
| `0x1814a4eb7` | lea32 | rax | CONSTRUCTOR | mov [rcx+0x0], rax |
| `0x1814a6e28` | lea32 | rax | CONSTRUCTOR | mov [rdx+0x0], rax |
| `0x18155a0e4` | lea32 | rax | CONSTRUCTOR | mov [rcx+0x0], rax |
| `0x1815de44a` | lea32 | rax | CONSTRUCTOR | mov [rdx+0x0], rax |
| `0x1815f73bf` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x1815f77df` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x1815f787f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |
| `0x18166579f` | lea32 | rax | CONSTRUCTOR | mov [r8+0x0], rax |

## 3. Holder vtable contents (at `0x181bb55e8`)

| slot | offset | fn | class |
|------|--------|-----|-------|
| [0] | `0x00` | `0x181a6e1a8` | RTTI_THUNK |
| [1] | `0x08` | `0x180a28d00` | OFFSET_THUNK |
| [2] | `0x10` | `0x180a28eb0` | FORWARDER |
| [3] | `0x18` | `0x180a2b620` | OTHER |
| [4] | `0x20` | `0x181a6e1a8` | RTTI_THUNK |
| [5] | `0x28` | `0x180a2d1b0` | OFFSET_THUNK |
| [6] | `0x30` | `0x180a28eb0` | FORWARDER |
| [7] | `0x38` | `0x180a35b20` | OTHER |
| [8] | `0x40` | `0x180a35fb8` | OTHER |
| [9] | `0x48` | `0x180a35f4c` | OTHER |
| [10] | `0x50` | `0x180a35ecc` | OTHER |
| [11] | `0x58` | `0x180a35d7c` | OTHER |
| [12] | `0x60` | `0x180a35fe4` | OTHER |
| [13] | `0x68` | `0x180a35fd8` | OTHER |
| [14] | `0x70` | `0x180a35c24` | OTHER |
| [15] | `0x78` | `0x180a35c24` | OTHER |
| [16] | `0x80` | `0x180a35c80` | OTHER |
| [17] | `0x88` | `0x1809db1d0` | OTHER |
| [18] | `0x90` | `0x1809db1d0` | OTHER |
| [19] | `0x98` | `0x1809db9b0` | OTHER |
| [20] | `0xa0` | `0x1809dc520` | OTHER |
| [21] | `0xa8` | `0x1809db9b0` | OTHER |
| [22] | `0xb0` | `0x180a16370` | OTHER |
| [23] | `0xb8` | `0x180a28d10` | OTHER |

Interpretation:
- `OFFSET_THUNK` — `lea rax, [rcx+N]; ret` (interface-pointer / multiple-inheritance adjustor).
- `RTTI_THUNK`   — `jmp qword ptr [rip+disp]` style import thunk (maps to type_info / vftable metadata).
- `FORWARDER`    — `mov rax, [rcx]; call [rax+K]` (forwards back through vtable slot K).
- `DESTRUCT`     — manipulates refcount at `[obj+0xc]`, rewrites `[obj]` vtable, and jumps to arena-free.
- `INVOKE`       — dereferences `[this+0x18]` (user callback) and tail-calls it.

## 4a. Direct-immediate dispatcher slots (readers of `0x181bb55e8` via call-indirect)

| slot offset | reader-site count | reader sites |
|-------------|-------------------|--------------|

No direct dispatch of the vtable immediate was observed — all 51 reader sites write the vtable pointer into a holder instance. The actual notify-fire path dereferences `[holder+0]` dynamically (not the global immediate), so its call sites cannot be pinned by immediate-scan alone. The vtable method classification in section 3 pins `INVOKE` separately: see suspected invoke slot below.

## 4b. Constructor chains → AddNotify entry points

### site `0x180a2894f`
- vtable store: `mov [r8+0x0], rax` @ `0x180a28955`
- enclosing fn: `0x180a28920`
- allocations preceding store:
    - `0x180a28945` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181bb4b90`

### site `0x180a289cf`
- vtable store: `mov [r8+0x0], rax` @ `0x180a289d5`
- enclosing fn: `0x180a289a0`
- allocations preceding store:
    - `0x180a289c5` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181bb58c0`

### site `0x180acfc8a`
- vtable store: `mov [rax+0x0], rcx` @ `0x180acfc99`
- enclosing fn: `0x180acf79a`
- allocations preceding store:
    - `0x180acf961` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180acf97c` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180acfa20` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180acfb41` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180acfb58` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180acfbcc` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x180acfbe6` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x180acfc11` → `EOSSDK_Alloc_Interface[0x518]@0x182d41b68`
    - `0x180acfc3a` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x180acfc81` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>

### site `0x180ad35b4`
- vtable store: `mov [rax+0x0], rcx` @ `0x180ad35ba`
- enclosing fn: `0x180ad2d8d`
- allocations preceding store:
    - `0x180ad2f15` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180ad2f2b` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180ad3054` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180ad306b` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180ad312f` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180ad3145` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180ad326e` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180ad3289` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180ad3335` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180ad3464` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180ad347b` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180ad34b6` → `EOSSDK_Alloc_Interface[0x160]@0x182d41b68`
    - `0x180ad3506` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x180ad3520` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x180ad353c` → `EOSSDK_Alloc_Interface[0x518]@0x182d41b68`
    - `0x180ad3565` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>

### site `0x180b214bf`
- vtable store: `mov [r8+0x0], rax` @ `0x180b214c5`
- enclosing fn: `0x180b21490`
- allocations preceding store:
    - `0x180b214b5` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181bdb808`

### site `0x180b2184f`
- vtable store: `mov [r8+0x0], rax` @ `0x180b21855`
- enclosing fn: `0x180b21820`
- allocations preceding store:
    - `0x180b21845` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181bdb910`

### site `0x180c1dcdf`
- vtable store: `mov [r8+0x0], rax` @ `0x180c1dce5`
- enclosing fn: `0x180c1dcb0`
- allocations preceding store:
    - `0x180c1dcd5` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181bec4e8`

### site `0x180c1dfdf`
- vtable store: `mov [r8+0x0], rax` @ `0x180c1dfe5`
- enclosing fn: `0x180c1dfb0`
- allocations preceding store:
    - `0x180c1dfd5` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181bebd78`

### site `0x180f9bbbf`
- vtable store: `mov [r8+0x0], rax` @ `0x180f9bbc5`
- enclosing fn: `0x180f9bb90`
- allocations preceding store:
    - `0x180f9bbb5` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers of enclosing fn (1):
    - `0x180f628d6`

### site `0x180fb80df`
- vtable store: `mov [r8+0x0], rax` @ `0x180fb80e5`
- enclosing fn: `0x180fb80b0`
- allocations preceding store:
    - `0x180fb80d5` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181c5b400`

### site `0x180fb817f`
- vtable store: `mov [r8+0x0], rax` @ `0x180fb8185`
- enclosing fn: `0x180fb8150`
- allocations preceding store:
    - `0x180fb8175` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181c5a8b0`

### site `0x180fb821f`
- vtable store: `mov [r8+0x0], rax` @ `0x180fb8225`
- enclosing fn: `0x180fb81f0`
- allocations preceding store:
    - `0x180fb8215` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181c5b010`

### site `0x180fb82af`
- vtable store: `mov [r8+0x0], rax` @ `0x180fb82b5`
- enclosing fn: `0x180fb8280`
- allocations preceding store:
    - `0x180fb82a5` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181c5b420`

### site `0x180fb834f`
- vtable store: `mov [r8+0x0], rax` @ `0x180fb8355`
- enclosing fn: `0x180fb8320`
- allocations preceding store:
    - `0x180fb8345` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181c5a8e0`

### site `0x180fec0c0`
- vtable store: `mov [rax+0x0], rcx` @ `0x180fec0ca`
- enclosing fn: `0x180feb960`
- allocations preceding store:
    - `0x180feba4f` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180febb67` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180febb7e` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180febc56` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180febd8f` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180febdaa` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180febe41` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180febf59` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180febf70` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180febff9` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x180fec013` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x180fec03f` → `EOSSDK_Alloc_Interface[0x518]@0x182d41b68`
    - `0x180fec06a` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x180fec0b7` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>

### site `0x180feccbb`
- vtable store: `mov [rax+0x0], rcx` @ `0x180feccc5`
- enclosing fn: `0x180fec96a`
- allocations preceding store:
    - `0x180feca76` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fecb9b` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fecbb2` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fecc0e` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x180fecc28` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x180fecc42` → `EOSSDK_Alloc_Interface[0x518]@0x182d41b68`
    - `0x180fecc70` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x180feccb2` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>

### site `0x180fed92b`
- vtable store: `mov [rax+0x0], rcx` @ `0x180fed93a`
- enclosing fn: `0x180fed479`
- allocations preceding store:
    - `0x180fed61f` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fed639` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fed6e0` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fed7ec` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fed802` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fed86c` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x180fed886` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x180fed8b1` → `EOSSDK_Alloc_Interface[0x518]@0x182d41b68`
    - `0x180fed8da` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x180fed922` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>

### site `0x180feed4a`
- vtable store: `mov [rax+0x0], rcx` @ `0x180feed54`
- enclosing fn: `0x180fee780`
- allocations preceding store:
    - `0x180fee8d2` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180feea15` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180feea30` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180feead3` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180feebf4` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180feec0b` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180feec8d` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x180feeca7` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x180feecd3` → `EOSSDK_Alloc_Interface[0x518]@0x182d41b68`
    - `0x180feecfe` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x180feed41` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>

### site `0x180ff0227`
- vtable store: `mov [rax+0x0], rcx` @ `0x180ff0236`
- enclosing fn: `0x180fef45d`
- allocations preceding store:
    - `0x180fef60a` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fef621` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fef75f` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fef776` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fef8bd` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fef8d4` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fefa02` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fefbbe` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fefbd5` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fefc22` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x180fefc44` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
- direct rel32 callers: <none>

### site `0x181016b2c`
- vtable store: `mov [rdx+0x0], rax` @ `0x181016b35`
- enclosing fn: `0x181016520`
- allocations preceding store:
    - `0x18101671e` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181016735` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181016742` → `EOSSDK_Alloc_Interface[0x98]@0x182d41b68`
    - `0x1810167b9` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x1810167d2` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x18101682d` → `EOSSDK_Alloc_Interface[0xb0]@0x182d41b68`
    - `0x181016866` → `EOSSDK_Alloc_Interface[0xa0]@0x182d41b68`
    - `0x1810168d4` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x181016963` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x181016985` → `EOSSDK_Alloc_Interface[0xf8]@0x182d41b68`
    - `0x1810169bd` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x1810169d7` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x1810169ed` → `EOSSDK_Alloc_Interface[0x68]@0x182d41b68`
    - `0x181016a1e` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181016a37` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016a58` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016a77` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016a95` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181016aae` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016acc` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181016ae0` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016b18` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers of enclosing fn (1):
    - `0x1810162a2`

### site `0x181016bd2`
- vtable store: `mov [rcx+0x0], rax` @ `0x181016bd8`
- enclosing fn: `0x181016520`
- allocations preceding store:
    - `0x18101671e` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181016735` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181016742` → `EOSSDK_Alloc_Interface[0x98]@0x182d41b68`
    - `0x1810167b9` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x1810167d2` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x18101682d` → `EOSSDK_Alloc_Interface[0xb0]@0x182d41b68`
    - `0x181016866` → `EOSSDK_Alloc_Interface[0xa0]@0x182d41b68`
    - `0x1810168d4` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x181016963` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x181016985` → `EOSSDK_Alloc_Interface[0xf8]@0x182d41b68`
    - `0x1810169bd` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x1810169d7` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x1810169ed` → `EOSSDK_Alloc_Interface[0x68]@0x182d41b68`
    - `0x181016a1e` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181016a37` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016a58` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016a77` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016a95` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181016aae` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016acc` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181016ae0` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016b18` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x181016bc7` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers of enclosing fn (1):
    - `0x1810162a2`

### site `0x181016d3d`
- vtable store: `mov [rdx+0x0], rax` @ `0x181016d49`
- enclosing fn: `0x181016520`
- allocations preceding store:
    - `0x18101671e` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181016735` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181016742` → `EOSSDK_Alloc_Interface[0x98]@0x182d41b68`
    - `0x1810167b9` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x1810167d2` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x18101682d` → `EOSSDK_Alloc_Interface[0xb0]@0x182d41b68`
    - `0x181016866` → `EOSSDK_Alloc_Interface[0xa0]@0x182d41b68`
    - `0x1810168d4` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x181016963` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x181016985` → `EOSSDK_Alloc_Interface[0xf8]@0x182d41b68`
    - `0x1810169bd` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x1810169d7` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x1810169ed` → `EOSSDK_Alloc_Interface[0x68]@0x182d41b68`
    - `0x181016a1e` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181016a37` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016a58` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016a77` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016a95` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181016aae` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016acc` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181016ae0` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016b18` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x181016bc7` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x181016c70` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181016c89` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181016cb6` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x181016cd8` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181016cf5` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
- direct rel32 callers of enclosing fn (1):
    - `0x1810162a2`

### site `0x18106534f`
- vtable store: `mov [r8+0x0], rax` @ `0x181065355`
- enclosing fn: `0x181065320`
- allocations preceding store:
    - `0x181065345` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181c7af18`

### site `0x18106598f`
- vtable store: `mov [r8+0x0], rax` @ `0x181065995`
- enclosing fn: `0x181065960`
- allocations preceding store:
    - `0x181065985` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181c79158`

### site `0x181099649`
- vtable store: `mov [rax+0x0], rcx` @ `0x181099656`
- enclosing fn: `0x181098b5a`
- allocations preceding store:
    - `0x181098d1d` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181098d34` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181098e65` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181098e80` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181098e94` → `EOSSDK_Alloc_Interface[0x60]@0x182d41b68`
    - `0x181098ffd` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181099018` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18109913c` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181099153` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18109926e` → `EOSSDK_Alloc_Interface[0x308]@0x182d41b68`
    - `0x1810992a2` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x1810992bd` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x1810992d1` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181099304` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181099324` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x18109933e` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181099354` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
- direct rel32 callers: <none>

### site `0x18109a258`
- vtable store: `mov [rax+0x0], rcx` @ `0x18109a262`
- enclosing fn: `0x181098b5a`
- allocations preceding store:
    - `0x181098d1d` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181098d34` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181098e65` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181098e80` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181098e94` → `EOSSDK_Alloc_Interface[0x60]@0x182d41b68`
    - `0x181098ffd` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181099018` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18109913c` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x181099153` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18109926e` → `EOSSDK_Alloc_Interface[0x308]@0x182d41b68`
    - `0x1810992a2` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x1810992bd` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x1810992d1` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x181099304` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181099324` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x18109933e` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x181099354` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
- direct rel32 callers: <none>

### site `0x1810fba73`
- vtable store: `mov [rcx+0x0], rax` @ `0x1810fba79`
- enclosing fn: `0x1810fb9e0`
- allocations preceding store:
    - `0x1810fba22` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x1810fba67` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers of enclosing fn (1):
    - `0x1810df48b`

### site `0x1810fd55f`
- vtable store: `mov [r8+0x0], rax` @ `0x1810fd565`
- enclosing fn: `0x1810fd530`
- allocations preceding store:
    - `0x1810fd555` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181c7b378`

### site `0x1810fd7ef`
- vtable store: `mov [r8+0x0], rax` @ `0x1810fd7f5`
- enclosing fn: `0x1810fd7c0`
- allocations preceding store:
    - `0x1810fd7e5` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181c7be80`

### site `0x1811021c8`
- vtable store: `mov [rdx+0x0], rax` @ `0x1811021ce`
- enclosing fn: `0x181102190`
- allocations preceding store:
    - `0x1811021bd` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers of enclosing fn (1):
    - `0x1810998fa`

### site `0x18115f93f`
- vtable store: `mov [r8+0x0], rax` @ `0x18115f945`
- enclosing fn: `0x18115f910`
- allocations preceding store:
    - `0x18115f935` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181c8da50`

### site `0x1811f257f`
- vtable store: `mov [r8+0x0], rax` @ `0x1811f2585`
- enclosing fn: `0x1811f2550`
- allocations preceding store:
    - `0x1811f2575` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181c97a20`

### site `0x1812d6c12`
- vtable store: `mov [rcx+0x0], rax` @ `0x1812d6c18`
- enclosing fn: `0x1812d6ba0`
- allocations preceding store:
    - `0x1812d6c06` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers of enclosing fn (2):
    - `0x1812d359f`
    - `0x1812d3722`

### site `0x1812d6e4f`
- vtable store: `mov [r8+0x0], rax` @ `0x1812d6e55`
- enclosing fn: `0x1812d6e20`
- allocations preceding store:
    - `0x1812d6e45` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181cb7168`

### site `0x1813b1b9f`
- vtable store: `mov [r8+0x0], rax` @ `0x1813b1ba5`
- enclosing fn: `0x1813b1b70`
- allocations preceding store:
    - `0x1813b1b95` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181cde7b0`

### site `0x1813b249f`
- vtable store: `mov [r8+0x0], rax` @ `0x1813b24a5`
- enclosing fn: `0x1813b2470`
- allocations preceding store:
    - `0x1813b2495` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181cdfa68`

### site `0x1813e0837`
- vtable store: `mov [rax+0x0], rcx` @ `0x1813e083d`
- enclosing fn: `0x1813e0110`
- allocations preceding store:
    - `0x1813e0373` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x1813e038a` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x1813e03fc` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x1813e0412` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x1813e04ed` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x1813e061a` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x1813e0631` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x1813e06be` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x1813e06d9` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x1813e074e` → `EOSSDK_Alloc_Interface[0x220]@0x182d41b68`
    - `0x1813e0790` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x1813e07ee` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x1813e082f` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181ce01b0`

### site `0x18140dc86`
- vtable store: `mov [rax+0x0], rcx` @ `0x18140dc90`
- enclosing fn: `0x18140d5e0`
- allocations preceding store:
    - `0x18140d78f` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18140d7a6` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18140d91c` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18140d933` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18140d9da` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18140d9eb` → `EOSSDK_Alloc_Interface[0x138]@0x182d41b68`
    - `0x18140da92` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18140dbb2` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18140dbc9` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18140dc29` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x18140dc43` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x18140dc7d` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>

### site `0x18143a711`
- vtable store: `mov [rcx+0x0], rax` @ `0x18143a717`
- enclosing fn: <unknown>
- allocations preceding store: <none found in fn window>
- direct rel32 callers: <none>

### site `0x18143ead0`
- vtable store: `mov [rax+0x0], rcx` @ `0x18143eae1`
- enclosing fn: `0x18143e107`
- allocations preceding store:
    - `0x18143e287` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18143e29e` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18143e3ef` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18143e406` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18143e540` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18143e557` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18143e637` → `EOSSDK_Alloc_Interface[0x308]@0x182d41b68`
    - `0x18143e66b` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x18143e686` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x18143e69b` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x18143e6d2` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x18143e6f2` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
    - `0x18143e70d` → `EOSSDK_Alloc_Interface[0x8]@0x182d41b68`
    - `0x18143e723` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18143e739` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18143e84e` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18143e864` → `EOSSDK_Alloc_Interface[0x30]@0x182d41b68`
    - `0x18143e883` → `EOSSDK_Alloc_Interface[0x0]@0x182d41b68`
- direct rel32 callers: <none>

### site `0x18149257f`
- vtable store: `mov [r8+0x0], rax` @ `0x181492585`
- enclosing fn: `0x181492550`
- allocations preceding store:
    - `0x181492575` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181cedb50`

### site `0x1814a4c20`
- vtable store: `mov [rcx+0x0], rax` @ `0x1814a4c26`
- enclosing fn: `0x1814a4c09`
- allocations preceding store: <none found in fn window>
- direct rel32 callers: <none>

### site `0x1814a4d70`
- vtable store: `mov [rcx+0x0], rax` @ `0x1814a4d76`
- enclosing fn: `0x1814a4d59`
- allocations preceding store: <none found in fn window>
- direct rel32 callers: <none>

### site `0x1814a4eb7`
- vtable store: `mov [rcx+0x0], rax` @ `0x1814a4ebd`
- enclosing fn: `0x1814a4e30`
- allocations preceding store:
    - `0x1814a4e66` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x1814a4eab` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers of enclosing fn (2):
    - `0x181491630`
    - `0x1814917c4`

### site `0x1814a6e28`
- vtable store: `mov [rdx+0x0], rax` @ `0x1814a6e2e`
- enclosing fn: `0x1814a6df0`
- allocations preceding store:
    - `0x1814a6e1d` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers of enclosing fn (1):
    - `0x18143f05e`

### site `0x18155a0e4`
- vtable store: `mov [rcx+0x0], rax` @ `0x18155a0ea`
- enclosing fn: `0x18155a070`
- allocations preceding store:
    - `0x18155a0d5` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers of enclosing fn (1):
    - `0x18154ea82`

### site `0x1815de44a`
- vtable store: `mov [rdx+0x0], rax` @ `0x1815de450`
- enclosing fn: `0x1815de3b0`
- allocations preceding store:
    - `0x1815de3ec` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
    - `0x1815de431` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers of enclosing fn (1):
    - `0x1815bf2db`

### site `0x1815f73bf`
- vtable store: `mov [r8+0x0], rax` @ `0x1815f73c5`
- enclosing fn: `0x1815f7390`
- allocations preceding store:
    - `0x1815f73b5` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181cfc340`

### site `0x1815f77df`
- vtable store: `mov [r8+0x0], rax` @ `0x1815f77e5`
- enclosing fn: `0x1815f77b0`
- allocations preceding store:
    - `0x1815f77d5` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181cfd530`

### site `0x1815f787f`
- vtable store: `mov [r8+0x0], rax` @ `0x1815f7885`
- enclosing fn: `0x1815f7850`
- allocations preceding store:
    - `0x1815f7875` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181cfc830`

### site `0x18166579f`
- vtable store: `mov [r8+0x0], rax` @ `0x1816657a5`
- enclosing fn: `0x181665770`
- allocations preceding store:
    - `0x181665795` → `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- direct rel32 callers: <none>
- vtable-slot xrefs in .rdata/.data (1):
    - `0x181d0c630`

## 5. Dispatcher chains → call-sites that invoke dispatch

## 6. Suspected OnClientActionRequired invoke signature

No INVOKE slot was identified inside the holder vtable (slots in section 3 are all destructor / offset-thunk / forwarder / RTTI). Conclusion: the `OnClientActionRequired` user callback is **not dispatched through this vtable** — the notify-manager (`0x182d41b68`) reads `[holder+0x18]` (the raw `user_callback` field stored at registration time) and calls it directly. This holder-vtable exists only to support destruction (`RemoveNotify*`), multiple-inheritance pointer adjustment, and RTTI.

Inferred signature (from notify-manager fan-out, not from the holder vtable):

```c
// invoke path, inlined in notify-manager (0x182d41b68) fan-out:
//   for each registered holder in list[kAntiCheatClient_ClientActionRequired]:
//       EOS_AntiCheatClient_OnClientActionRequiredCallback cb = holder[0x18];
//       void* client_data                                       = holder[0x20];
//       cb(client_data, &info);  // info is the notification payload
```

The holder vtable (`0x181bb55e8`) governs lifetime only. Its hot slot on `RemoveNotifyClientActionRequired` is the destructor.
