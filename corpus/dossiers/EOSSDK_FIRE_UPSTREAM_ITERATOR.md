# EOSSDK fire-method upstream iterator carve (Stage 84)

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- ImageBase: `0x180000000`
- Fire method VA: `0x180a12200` (subject vtable slot `0xa0`)
- Holder stride: `0x28`
- Function-start candidates (INT3-preceded): **48882**
- Direct E8 callers of fire: **0**
- Indirect `call [reg+0xa0]` sites: **120**
- Unique enclosing fns for all sites: **97**
- Iterator candidates (loop around site): **4**
- Loop sites (back-edge straddling site + stride-0x28): **8**
- Selected iterator fn: **`0x181053780`**

## 1. All direct E8 callers of 0x180a12200

| site VA | enclosing fn |
|---------|--------------|
| <none> | <none> |

## 2. All indirect `call qword ptr [reg + 0xa0]` sites (subject vtable slot 0xa0)

Only enclosing fns that disassemble as containing a call to [reg+0xa0] near a holder-stride loop will be classed as iterator candidates.  The full list is deduplicated by enclosing fn:

| site VA | enclosing fn |
|---------|--------------|
| `0x1809e4e27` | `0x1809e4ca0` |
| `0x180c0726e` | `0x180c07190` |
| `0x180e75494` | `0x180e75480` |
| `0x180e76064` | `0x180e76050` |
| `0x180e76f89` | `0x180e76f70` |
| `0x180e77bd8` | `0x180e77ba0` |
| `0x180e78e38` | `0x180e78df0` |
| `0x180e79b84` | `0x180e79b70` |
| `0x180e7b952` | `0x180e7b930` |
| `0x180e7c504` | `0x180e7c4f0` |
| `0x180e7d958` | `0x180e7d910` |
| `0x180e7f81e` | `0x180e7f800` |
| `0x180e81d88` | `0x180e81d50` |
| `0x180e8e01e` | `0x180e8e000` |
| `0x180e8f964` | `0x180e8f940` |
| `0x180e94122` | `0x180e94100` |
| `0x180e95b62` | `0x180e95b40` |
| `0x180e97402` | `0x180e973e0` |
| `0x180e99248` | `0x180e99210` |
| `0x180e9bde4` | `0x180e9bdd0` |
| `0x180ebd0b9` | `0x180ebcfd0` |
| `0x180ebf393` | `0x180ebf350` |
| `0x180ecf7c2` | `0x180ecf6d0` |
| `0x180f11a76` | `0x180f11940` |
| `0x180f12158` | `0x180f12030` |
| `0x180ffc422` | `0x180ffc41e` |
| `0x18100cf4a` | `0x18100bf80` |
| `0x18100e48d` | `0x18100e3a6` |
| `0x18100f68d` | `0x18100efa0` |
| `0x181012690` | `0x181012500` |
| `0x18101421c` | `0x181013b90` |
| `0x1810165a7` | `0x181016520` |
| `0x181035711` | `0x181034330` |
| `0x181035bf2` | `0x181035b00` |
| `0x181036797` | `0x181036400` |
| `0x1810372f8` | `0x181037190` |
| `0x181037ac3` | `0x181037a80` |
| `0x181038e37` | `0x181038590` |
| `0x18103c389` | `0x18103bd90` |
| `0x181053dfa` | `0x181053780` |
| `0x181068613` | `0x1810679a0` |
| `0x1810892fc` | `0x1810892f0` |
| `0x1810f8cbb` | `0x1810f8890` |
| `0x181148e13` | `0x181148c30` |
| `0x1812760d6` | `0x181275d44` |
| `0x18135cf81` | `0x18135c960` |
| `0x18136d5dc` | `0x18136cfc0` |
| `0x18136de36` | `0x18136d8c2` |
| `0x1813d110b` | `0x1813d0ad1` |
| `0x1813fc764` | `0x1813fc6d8` |
| `0x1813fd83a` | `0x1813fd720` |
| `0x18145cea7` | `0x18145ca30` |
| `0x18145d854` | `0x18145d5e0` |
| `0x18147712b` | `0x181476d70` |
| `0x181489cfe` | `0x181488e50` |
| `0x1814d8eb8` | `0x1814d8cd0` |
| `0x181681250` | `0x181681200` |
| `0x1816812af` | `0x181681290` |
| `0x1816877c4` | `0x181687790` |
| `0x18171d896` | `0x18171d870` |
| `0x18171dc18` | `0x18171dc00` |
| `0x18171dcc7` | `0x18171dcb0` |
| `0x18171dd11` | `0x18171dd00` |
| `0x18171dd5b` | `0x18171dd40` |
| `0x18171de8b` | `0x18171de70` |
| `0x18171dfbb` | `0x18171dfa0` |
| `0x18171e175` | `0x18171e0d0` |
| `0x18171e666` | `0x18171e650` |
| `0x18171e731` | `0x18171e720` |
| `0x18171e7f7` | `0x18171e7b0` |
| `0x18171e97c` | `0x18171e970` |
| `0x18171e9c5` | `0x18171e9b0` |
| `0x18171ec0b` | `0x18171ebf0` |
| `0x18171ed6b` | `0x18171ed10` |
| `0x18171f064` | `0x18171f010` |
| `0x18171f0e4` | `0x18171f0b0` |
| `0x1817203ba` | `0x181720390` |
| `0x18172048b` | `0x181720460` |
| `0x18172061b` | `0x1817205f0` |
| `0x1817207cb` | `0x1817207b0` |
| `0x181722a98` | `0x181722a70` |
| `0x1817230e6` | `0x1817230a0` |
| `0x18172735f` | `0x1817272f0` |
| `0x18173f78e` | `0x18173f770` |
| `0x18179650f` | `0x181795e90` |
| `0x1817dc075` | `0x1817dbf80` |
| `0x1817dcd46` | `0x1817dcd00` |
| `0x1817f40e7` | `0x1817f40c0` |
| `0x181819116` | `0x181819060` |
| `0x18183b330` | `0x18183b260` |
| `0x181860b18` | `0x18185f9c0` |
| `0x18186d018` | `0x18186cbc0` |
| `0x18186ed85` | `0x18186e410` |
| `0x181895ca8` | `0x181895c90` |
| `0x1818ab582` | `0x1818ab560` |
| `0x1818caa2d` | `0x1818ca9f0` |
| `0x1818cedc1` | `0x1818ce810` |

(total indirect sites: **120**, unique enclosing fns: **97**)

## 3. Iterator candidates (enclosing fn body contains a loop around the fire-call site)

| fn VA | site count | insn count | iter-header detected | stride insns | straddling back-edges |
|-------|-----------|-----------|----------------------|--------------|------------------------|
| `0x18100efa0` | 2 | 1135 | no | 4 | 10 |
| `0x181013b90` | 2 | 1180 | yes | 2 | 14 |
| `0x181053780` | 3 | 1236 | no | 12 | 8 |
| `0x18136d8c2` | 3 | 1118 | no | 12 | 2 |

## 4. Selected iterator function

- Iterator fn VA: **`0x181053780`**
- Anchor fire-call site VA: **`0x1810540aa`**
- Insn count: **1236**

### 4b. Stride-0x28 holder advance

| va | reg | insn |
|----|-----|------|
| `0x181053a1f` | rbx | `lea rbx, [rax + rax*4]` |
| `0x181053de7` | rcx | `lea rcx, [rax + rax*4]` |
| `0x18105409e` | r15 | `lea r15, [rax + rax*4]` |
| `0x18105493a` | rcx | `lea rcx, [rax + rax*4]` |

### 4c. Loop back-edges straddling the fire-call site

| va | target | insn |
|----|--------|------|
| `0x18105413b` | `0x181054083` | `jmp 0x181054083` |
| `0x1810541d1` | `0x181053f6d` | `je 0x181053f6d` |
| `0x1810541e7` | `0x181053f6d` | `jmp 0x181053f6d` |

### 4d. Textbook loop interpretation

```
```

## 5. Subject list structure (per Stage 61/76 + this stage)

```c
struct Subject {
    void**  vtable;              // +0x00 - slot 0xa0 == 0x180a12200 (fire)
    ...
    HolderBase* head;            // (iterator-driven; offsets not pinned)
    HolderBase* tail;            // (iterator-driven; offsets not pinned)
};

struct HolderBase {   // stride = 0x28 bytes
    void**  vtable;              // +0x00 holder vtable (0x181bb55e8)
    ...
    void*   user_callback;       // +0x18 - the raw user cb pointer
    void*   client_data;         // +0x20
};
```

## 6. Iterator's upstream callers (the notify-fire entry point)

The iterator at `0x181053780` is referenced from **1** site(s):

| caller site | kind | enclosing fn |
|-------------|------|--------------|
| `0x18103564f` | lea_rip | `0x181034330` |

**Notify-fire entry point (most-frequent enclosing fn): `0x181034330`**

Narrative: when the anti-cheat kernel-side evaluation raises an
`ActionRequired` decision for a given handle, control reaches this entry
point, which loads the appropriate `Subject` instance (one of the 38
known from Stage 61), and calls the iterator above.  The iterator then
walks `[subject+head .. subject+tail)` at stride 0x28, invoking the fire
method 0x180a12200 once per holder.  The fire method itself builds the
CallbackInfo struct and invokes `holder.user_callback(client_data,
&info)` exactly once -- that is the 36/38 fan-out origin.

## 7. Counts summary

- direct_callers_of_fire: **0**
- indirect_slot_callers_of_fire: **120**
- iterator_candidates: **4**
- loop_sites: **8**
- iterator_callers: **1**
