# SVC Service-Body Singleton 0x4d45e0 — Deep Structure (Stage 67)

Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)
Singleton VA: **`0x4d45e0`**

## Hit summary

- Total byte-matches for 4-byte LE `0x004d45e0` across sections: **6**
  - `.text` hits: 6
  - non-.text hits: 0  (data references — likely a pointer in .rdata)
- Readers (code gets pointer / dereferences): **6**
- Writers (mem-write to [0x4d45e0+0]): **0**
- Address-takers (lea reg,[0x4d45e0]): **0**
- Unclassified: **0**

## Writers (singleton init / mutation)

_No direct mem-writes to `[0x4d45e0]` — the singleton is probably BSS-zero-initialised, then populated via address-taken `lea`+`mov [eax+N]` sequences._

## Address-takers (lea reg, [0x4d45e0])

_(none found)_

## Readers (singleton pointer-loads)

Total: 6.  Each row shows the site that loads the singleton into a register / pushes it, and the subsequent `[reg+N]` offsets accessed before the register is clobbered or a branch is taken.

| site VA | enclosing fn | insn | follow-up offsets |
| ------- | ------------ | ---- | ----------------- |
| `0x42a703` | `0x42a700` | `mov ecx, 0x4d45e0` | (none) |
| `0x42b715` | `0x42b650` | `mov ecx, 0x4d45e0` | (none) |
| `0x42b76b` | `0x42b650` | `mov ecx, 0x4d45e0` | (none) |
| `0x42b775` | `0x42b650` | `mov ecx, 0x4d45e0` | (none) |
| `0x42c48c` | `0x42c430` | `mov ecx, 0x4d45e0` | (none) |
| `0x42c683` | `0x42c680` | `mov ecx, 0x4d45e0` | (none) |

## Struct layout — offsets accessed off the singleton

Max N observed: **0x54**  ⇒  minimum struct size ≥ **88 bytes**
Distinct offsets: **15**

| offset | label (semantic guess) | r/w | accesses | first access VA | first access insn | first access fn |
| ------ | ---------------------- | --- | -------- | --------------- | ----------------- | --------------- |
| `+0x0` | state[0] / ctor-written dword (read by Teardown & method 0x4241e0) | r:2,w:1 | 3 | `0x42420f` | `mov eax, dword ptr [edi]` | `0x4241e0` |
| `+0x4` | state[1] / ctor-written dword | r:1,w:1 | 2 | `0x42422a` | `mov eax, dword ptr [edi + 4]` | `0x4241e0` |
| `+0x8` | state[2] / ctor-written dword (hot — read 5x inside 0x424350) | r:6,w:1 | 7 | `0x42421c` | `mov eax, dword ptr [edi + 8]` | `0x4241e0` |
| `+0xc` | state[3] / ctor-written dword (read by method 0x424500 at +0xc) | r:3,w:1 | 4 | `0x424238` | `mov eax, dword ptr [edi + 0xc]` | `0x4241e0` |
| `+0x10` | state[4] / ctor-written dword | r:2,w:1 | 3 | `0x424246` | `mov eax, dword ptr [edi + 0x10]` | `0x4241e0` |
| `+0x14` | state[5] / ctor-written dword | r:1,w:1 | 2 | `0x424254` | `mov eax, dword ptr [edi + 0x14]` | `0x4241e0` |
| `+0x18` | state[6] / ctor-written dword | r:1,w:1 | 2 | `0x424262` | `mov eax, dword ptr [edi + 0x18]` | `0x4241e0` |
| `+0x1c` | state[7] / read-only dword (initial zero from BSS) | r:1 | 1 | `0x424270` | `mov eax, dword ptr [edi + 0x1c]` | `0x4241e0` |
| `+0x20` | std::string #1 .buf[0..15] (SSO buffer; xmmword-zeroed) | w:1 | 1 | `0x424158` | `movups xmmword ptr [ecx + 0x20], xmm0` | `0x424120` |
| `+0x30` | std::string #1 .size (qword zeroed) | w:1 | 1 | `0x424150` | `movsd qword ptr [ecx + 0x30], xmm0` | `0x424120` |
| `+0x38` | std::string #1 .capacity = 7  (MSVC SSO sentinel) | w:1 | 1 | `0x42415c` | `mov dword ptr [ecx + 0x38], 7` | `0x424120` |
| `+0x3c` | ??? dword = 3  (small enum/flag) | w:1 | 1 | `0x424163` | `mov dword ptr [ecx + 0x3c], 3` | `0x424120` |
| `+0x40` | std::string #2 .buf[0..15] (lea eax,[ecx+0x40] -> uses inline buf addr) | r:1,w:1 | 2 | `0x42416a` | `lea eax, [ecx + 0x40]` | `0x424120` |
| `+0x50` | std::string #2 .size = 0 | w:1 | 1 | `0x424174` | `mov dword ptr [ecx + 0x50], 0` | `0x424120` |
| `+0x54` | std::string #2 .capacity = 7  (MSVC SSO sentinel) | w:1 | 1 | `0x42417b` | `mov dword ptr [ecx + 0x54], 7` | `0x424120` |

## Init site

Chosen init method VA = **`0x424350`**

Ranking of thiscall methods by low-offset (< 0x20) writes — the method with the most low-offset writes is the struct's primary constructor:

| method | low-offset writes (<0x20) | high-offset writes (>=0x20) | total writes |
| ------ | ------------------------- | --------------------------- | ------------ |
| `0x424350` | 7 | 0 | 7 |
| `0x424120` | 0 | 7 | 7 |
| `0x4241e0` | 0 | 0 | 0 |
| `0x424500` | 0 | 0 | 0 |
| `0x424520` | 0 | 0 | 0 |
| `0x425570` | 0 | 0 | 0 |

Context from Stage 48: ServiceMain `0x42b650` executes the following sequence:

```
0x42b715  mov  ecx, 0x4d45e0        ; this = singleton
0x42b71a  push eax                  ; argv-derived arg
0x42b71b  call 0x424350             ; <-- INIT (writes +0x00..+0x18)
0x42b720  test al, al               ; init result
0x42b722  je   0x42b86b             ; bail on failure
0x42b728  mov  [0x4d4674], 4        ; SERVICE_RUNNING (sibling global)
...       SetServiceStatus(SERVICE_RUNNING)
0x42b76b  mov  ecx, 0x4d45e0
0x42b770  call 0x425570             ; Run() — main dispatcher (uses 0x5f0-byte stack frame)
0x42b775  mov  ecx, 0x4d45e0
0x42b77a  call 0x424520             ; Teardown() — reads +0x00, +0xc, +0x10
```

So the singleton is **BSS-zero-initialised** then populated incrementally by method `0x424350` (first-phase, called with an argv-derived arg), while method `0x424120` (called much later, from `0x42c683` via a different top-level handler path) writes the `std::string`-like fields at `+0x20..+0x54`.

## Semantic field labels (inferred)

Classification rules used:

- `+0x00`           : vtable pointer or primary state word
- `+0x04 .. +0x1f`  : small state flags / counters / handles
- `+0x20 .. +0x7f`  : object pointers (pipe handles, mutexes, events, broker handle)
- `+0x80 .. +0x1ff` : sub-structs (CRITICAL_SECTION 24 B, work-queue head/tail, etc)
- `+0x200+`         : larger inline buffers (name strings, config blobs)

Note: the broker-handle offset is pinned by Stage 48 at `0x4d4660` (SERVICE_STATUS_HANDLE)
which sits **outside** this singleton — it is a sibling global, not a field of 0x4d45e0.

## Thiscall methods dispatched on singleton (ecx = 0x4d45e0)

Each method below is called with `ecx = 0x4d45e0` (fastcall `this`-pointer).
Field accesses are mined via forward register-taint starting at the entry point.

### method `0x424120`  // (invoked from 0x42c683)

| offset | r/w | first VA | insn |
| ------ | --- | -------- | ---- |
| `+0x20` | w:1 | `0x424158` | `movups xmmword ptr [ecx + 0x20], xmm0` |
| `+0x30` | w:1 | `0x424150` | `movsd qword ptr [ecx + 0x30], xmm0` |
| `+0x38` | w:1 | `0x42415c` | `mov dword ptr [ecx + 0x38], 7` |
| `+0x3c` | w:1 | `0x424163` | `mov dword ptr [ecx + 0x3c], 3` |
| `+0x40` | r:1,w:1 | `0x42416a` | `lea eax, [ecx + 0x40]` |
| `+0x50` | w:1 | `0x424174` | `mov dword ptr [ecx + 0x50], 0` |
| `+0x54` | w:1 | `0x42417b` | `mov dword ptr [ecx + 0x54], 7` |

### method `0x4241e0`  // (tail-called from 0x42a703)

| offset | r/w | first VA | insn |
| ------ | --- | -------- | ---- |
| `+0x0` | r:1 | `0x42420f` | `mov eax, dword ptr [edi]` |
| `+0x4` | r:1 | `0x42422a` | `mov eax, dword ptr [edi + 4]` |
| `+0x8` | r:1 | `0x42421c` | `mov eax, dword ptr [edi + 8]` |
| `+0xc` | r:1 | `0x424238` | `mov eax, dword ptr [edi + 0xc]` |
| `+0x10` | r:1 | `0x424246` | `mov eax, dword ptr [edi + 0x10]` |
| `+0x14` | r:1 | `0x424254` | `mov eax, dword ptr [edi + 0x14]` |
| `+0x18` | r:1 | `0x424262` | `mov eax, dword ptr [edi + 0x18]` |
| `+0x1c` | r:1 | `0x424270` | `mov eax, dword ptr [edi + 0x1c]` |

### method `0x424350`  // (argv parse / arg validate — called with push eax; before SetServiceStatus(RUNNING))

| offset | r/w | first VA | insn |
| ------ | --- | -------- | ---- |
| `+0x0` | w:1 | `0x42437f` | `mov dword ptr [esi], eax` |
| `+0x4` | w:1 | `0x424418` | `mov dword ptr [esi + 4], eax` |
| `+0x8` | w:1,r:5 | `0x42443c` | `mov dword ptr [esi + 8], eax` |
| `+0xc` | w:1 | `0x42439a` | `mov dword ptr [esi + 0xc], eax` |
| `+0x10` | w:1 | `0x424496` | `mov dword ptr [esi + 0x10], eax` |
| `+0x14` | w:1 | `0x4244ad` | `mov dword ptr [esi + 0x14], eax` |
| `+0x18` | w:1 | `0x4244c4` | `mov dword ptr [esi + 0x18], eax` |

### method `0x424500`  // (invoked from 0x42c48c)

| offset | r/w | first VA | insn |
| ------ | --- | -------- | ---- |
| `+0xc` | r:1 | `0x424500` | `mov eax, dword ptr [ecx + 0xc]` |

### method `0x424520`  // Teardown() — cleanup after Run returns

| offset | r/w | first VA | insn |
| ------ | --- | -------- | ---- |
| `+0x0` | r:1 | `0x424568` | `mov eax, dword ptr [ecx]` |
| `+0xc` | r:1 | `0x424562` | `mov eax, dword ptr [ecx + 0xc]` |
| `+0x10` | r:1 | `0x424570` | `mov eax, dword ptr [ecx + 0x10]` |

### method `0x425570`  // Run() — service-body main dispatcher

_No offset accesses mined (callees may indirect through vtbl / clobber ecx early)._

## Raw hit list (byte-grep)

| section | file_off | va |
| ------- | -------- | -- |
| `.text` | `0x29b04` | `0x42a704` |
| `.text` | `0x2ab16` | `0x42b716` |
| `.text` | `0x2ab6c` | `0x42b76c` |
| `.text` | `0x2ab76` | `0x42b776` |
| `.text` | `0x2b88d` | `0x42c48d` |
| `.text` | `0x2ba84` | `0x42c684` |
