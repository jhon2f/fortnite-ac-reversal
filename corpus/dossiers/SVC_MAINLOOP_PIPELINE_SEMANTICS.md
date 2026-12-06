# svc.exe main loop - 13-stage pipeline semantic labeling (Stage 82)

Loop span **0x4257a0..0x4276b0** (per-record body).  
Pipeline shape confirmed Stage 71 (no byte-opcode cmp precedes any call; rec[0] is a DWORD buffer pointer, not an 8-bit opcode). Each iteration applies a fixed sequence of **13** stage handlers to one 0x24-byte work-item record.

Stage 75 established the top-3 are pure C++ runtime (free / operator new / `std::string::assign`); they are the most-hit cells because every stage body allocates, copies, or frees intermediates.

## Per-stage semantic roles

| # | Handler VA | Label | Role | Stage71 count | Observed | First call VA | Top [rec+off] arg sources | Top [rec+off] return writes |
|---|------------|-------|------|---------------|----------|---------------|--------------------------|----------------------------|
| 1 | 0x0044c724 | CRT_FREE | CLEANUP | 33 | 33 | 0x004257ae | - | - |
| 2 | 0x00416d10 | HMAP_INS | MAP_INSERT | 1 | 1 | 0x004257ea | - | - |
| 3 | 0x004049e0 | STR_ASSIGN | COPY | 17 | 17 | 0x00425813 | - | - |
| 4 | 0x0044c6f4 | CRT_NEW | ALLOCATE | 22 | 22 | 0x004258bd | - | - |
| 5 | 0x00485720 | MEMCPY | COPY | 11 | 11 | 0x00425929 | - | - |
| 6 | 0x00402b50 | STR_COPY | COPY | 12 | 12 | 0x00425947 | - | - |
| 7 | 0x00428150 | COMPOSITE | COMPOSITE | 1 | 2 | 0x00425b22 | - | - |
| 8 | 0x00414430 | VSNPRINTF | FORMAT | 4 | 4 | 0x00425fdc | - | - |
| 9 | 0x004139f0 | VEC34 | VECTOR_INSERT | 3 | 3 | 0x00426779 | - | - |
| 10 | 0x00413440 | DISPATCHER_24 | DISPATCH | 1 | 1 | 0x004267a8 | - | - |
| 11 | 0x0040a2a0 | LOGGER | LOG | 1 | 1 | 0x00426e19 | - | - |
| 12 | 0x00428c30 | LIST34_INS | VECTOR_INSERT | 1 | 2 | 0x00426ff6 | - | - |
| 13 | 0x00428fc0 | LIST38_INS | VECTOR_INSERT | 1 | 1 | 0x00427470 | - | - |

Stage roles tally: ALLOCATE=1, COPY=3, FORMAT=1, MAP_INSERT=1, VECTOR_INSERT=3, COMPOSITE=1, DISPATCH=1, LOG=1, CLEANUP=1  
Total stages labeled: **13**

## End-to-end pipeline flow (first-call order inside loop body)

```
   svc main-loop body @ 0x4257a0 .. 0x4276b0
       |
       |   per work-item record (stride 0x24, iterator in EAX)
       v
   Stage  1 [-] CRT_FREE        @ 0x004257ae  (33 calls)  CLEANUP
   Stage  2 [M] HMAP_INS        @ 0x004257ea  ( 1 call )  MAP_INSERT
   Stage  3 [=] STR_ASSIGN      @ 0x00425813  (17 calls)  COPY
   Stage  4 [+] CRT_NEW         @ 0x004258bd  (22 calls)  ALLOCATE
   Stage  5 [=] MEMCPY          @ 0x00425929  (11 calls)  COPY
   Stage  6 [=] STR_COPY        @ 0x00425947  (12 calls)  COPY
   Stage  7 [C] COMPOSITE       @ 0x00425b22  ( 2 calls)  COMPOSITE
   Stage  8 [%] VSNPRINTF       @ 0x00425fdc  ( 4 calls)  FORMAT
   Stage  9 [V] VEC34           @ 0x00426779  ( 3 calls)  VECTOR_INSERT
   Stage 10 [*] DISPATCHER_24   @ 0x004267a8  ( 1 call )  DISPATCH
   Stage 11 [L] LOGGER          @ 0x00426e19  ( 1 call )  LOG
   Stage 12 [V] LIST34_INS      @ 0x00426ff6  ( 2 calls)  VECTOR_INSERT
   Stage 13 [V] LIST38_INS      @ 0x00427470  ( 1 call )  VECTOR_INSERT
       |
       v
   backedge 0x4276b0 -> 0x4257a0  (next record, add eax, 0x24)
```

## Semantic flow narrative (one record)

The pipeline collapses to this canonical sequence for every record:

1. **ALLOCATE** - Stage body opens by invoking `operator new` (0x44c6f4) to reserve scratch storage for the record's heap-backed string / vector fields when the SSO threshold is exceeded.
2. **COPY** - Record string fields are populated via three distinct string helpers:
   - `std::string::assign` (0x4049e0): SSO assign-from-C-string, the main record->field copier.
   - `std::string` copy ctor (0x402b50): intra-record string clone.
   - SSE `memcpy` (0x485720): bulk buffer region move.
3. **FORMAT** - A `vsnprintf`-shaped wrapper (0x414430) stringifies numeric / handle fields into the record's text buffer.
4. **VECTOR / MAP INSERTS** - The record is appended to both a stride-0x34 vector (0x4139f0 / 0x428c30) and a stride-0x38 list (0x428fc0), and inserted into a hashmap keyed by [0x4cbf78] (0x416d10 - SEH-guarded).
5. **DISPATCH** - Control reaches the 24-event emit dispatcher at **0x413440** exactly once per record: this is the single detection / telemetry emission point. Stage 63 enumerated 24 downstream event IDs.
6. **LOG** - `0x40a2a0` writes the structured log line.
7. **CLEANUP** - The 33 `operator delete` calls (0x44c724) drain every allocation this stage created back to the heap; they are interleaved between stages (each stage frees the intermediates of the previous one), not bunched at the tail.

## Stage-by-stage argument / return-value evidence

### 0x0044c724  **CRT_FREE**  _(role: CLEANUP)_

- Call-site count in loop body: **33**  
- First call VA: `0x004257ae`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).

  Sample call-site arg setups:
  - `0x004257ae` -> ecx=reg:edi; [esp+0x0]=reg:edi; [esp+0x4]=rec_ptr+0x24
  - `0x00426831` -> ecx=mem:dword ptr [esi + 0x68]; [esp+0x0]=mem:dword ptr [esi + 0x68]; [esp+0x4]=reg:eax
  - `0x0042688a` -> ecx=reg:dword ptr [ecx - 4]; [esp+0x0]=reg:dword ptr [ecx - 4]; [esp+0x4]=mem:dword ptr [edi + 0x2c]
  - `0x004268fc` -> ecx=reg:dword ptr [edi - 4]; [esp+0x0]=reg:dword ptr [edi - 4]; [esp+0x4]=mem:dword ptr [esi + 0x6c]

### 0x00416d10  **HMAP_INS**  _(role: MAP_INSERT)_

- Call-site count in loop body: **1**  
- First call VA: `0x004257ea`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).

  Sample call-site arg setups:
  - `0x004257ea` -> ecx=mem:dword ptr [ecx + 4]; [esp+0x0]=mem:[esi+0x4a0]; [esp+0x4]=mem:dword ptr [eax]; [esp+0x8]=mem:dword ptr [ecx + 4]

### 0x004049e0  **STR_ASSIGN**  _(role: COPY)_

- Call-site count in loop body: **17**  
- First call VA: `0x00425813`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).
- Common immediate push args: `0x20`x4, `0x4bbf40`x3, `0x4bc26e`x1, `0x4bc234`x1, `0x4bc265`x1

  Sample call-site arg setups:
  - `0x00425813` -> ecx=mem:[esi+0x7c]; [esp+0x0]=0x4bc26e
  - `0x0042597d` -> ecx=mem:[esi+0x410]; [esp+0x0]=0x4bc234
  - `0x00425aed` -> ecx=mem:[esi+0x488]; [esp+0x0]=0x4bc265
  - `0x00425b49` -> ecx=mem:[esi+0x3f8]; [esp+0x0]=0x4bc22b

### 0x0044c6f4  **CRT_NEW**  _(role: ALLOCATE)_

- Call-site count in loop body: **22**  
- First call VA: `0x004258bd`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).

  Sample call-site arg setups:
  - `0x004258bd` -> ecx=mem:[esi+0x120]; [esp+0x0]=mem:[ecx+0x24]
  - `0x004258fd` -> ecx=mem:[esi+0x120]; [esp+0x0]=mem:[ecx+0x1]
  - `0x00425a2d` -> ecx=mem:[esi+0x154]; [esp+0x0]=mem:[ecx+0x24]
  - `0x00425a6d` -> ecx=mem:[esi+0x154]; [esp+0x0]=mem:[ecx+0x1]

### 0x00485720  **MEMCPY**  _(role: COPY)_

- Call-site count in loop body: **11**  
- First call VA: `0x00425929`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).

  Sample call-site arg setups:
  - `0x00425929` -> ecx=mem:dword ptr [esi + 0x18]; [esp+0x0]=reg:eax; [esp+0x4]=mem:dword ptr [esi + 0x18]; [esp+0x8]=mem:dword ptr [esi + 0x1c]
  - `0x00425a99` -> ecx=mem:dword ptr [esi + 0x18]; [esp+0x0]=reg:eax; [esp+0x4]=mem:dword ptr [esi + 0x18]; [esp+0x8]=mem:dword ptr [esi + 0x1c]
  - `0x00425c59` -> ecx=mem:dword ptr [esi + 0x18]; [esp+0x0]=reg:eax; [esp+0x4]=mem:dword ptr [esi + 0x18]; [esp+0x8]=mem:dword ptr [esi + 0x1c]
  - `0x00425dc9` -> ecx=mem:dword ptr [esi + 0x18]; [esp+0x0]=reg:eax; [esp+0x4]=mem:dword ptr [esi + 0x18]; [esp+0x8]=mem:dword ptr [esi + 0x1c]

### 0x00402b50  **STR_COPY**  _(role: COPY)_

- Call-site count in loop body: **12**  
- First call VA: `0x00425947`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).

  Sample call-site arg setups:
  - `0x00425947` -> ecx=mem:[esi+0x138]; [esp+0x0]=mem:[esi+0x4a0]
  - `0x00425ab7` -> ecx=mem:[esi+0x16c]; [esp+0x0]=mem:[esi+0x4b8]
  - `0x00425c77` -> ecx=mem:[esi+0x1d4]; [esp+0x0]=mem:[esi+0x4f8]
  - `0x00425de7` -> ecx=mem:[esi+0x208]; [esp+0x0]=mem:[esi+0x54c]

### 0x00428150  **COMPOSITE**  _(role: COMPOSITE)_

- Call-site count in loop body: **2**  
- First call VA: `0x00425b22`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).

  Sample call-site arg setups:
  - `0x00425b22` -> ecx=mem:[esi+0x188]; [esp+0x0]=mem:[esi+0x488]; [esp+0x4]=mem:dword ptr [eax + 8]
  - `0x0042671c` -> ecx=mem:[esi+0x328]; [esp+0x0]=mem:[esi+0xe0]; [esp+0x4]=mem:dword ptr [esi + 0x540]

### 0x00414430  **VSNPRINTF**  _(role: FORMAT)_

- Call-site count in loop body: **4**  
- First call VA: `0x00425fdc`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).
- Common immediate push args: `0x20`x4, `0x4bbf40`x3, `0x4bbf32`x1

  Sample call-site arg setups:
  - `0x00425fdc` -> [esp+0x0]=mem:[esi+0xe0]; [esp+0x4]=0x20; [esp+0x8]=0x4bbf32; [esp+0xc]=reg:eax; [esp+0x10]=reg:ecx
  - `0x004261a2` -> ecx=mem:[esi+0x28c]; [esp+0x0]=mem:[esi+0xe0]; [esp+0x4]=0x20; [esp+0x8]=0x4bbf40; [esp+0xc]=mem:dword ptr [esi + 0x4e8]
  - `0x00426372` -> ecx=mem:[esi+0x2c0]; [esp+0x0]=mem:[esi+0xe0]; [esp+0x4]=0x20; [esp+0x8]=0x4bbf40; [esp+0xc]=mem:dword ptr [eax + 0x24]
  - `0x00426542` -> ecx=mem:[esi+0x2f4]; [esp+0x0]=mem:[esi+0xe0]; [esp+0x4]=0x20; [esp+0x8]=0x4bbf40; [esp+0xc]=mem:dword ptr [eax + 0x30]

### 0x004139f0  **VEC34**  _(role: VECTOR_INSERT)_

- Call-site count in loop body: **3**  
- First call VA: `0x00426779`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).
- Common immediate push args: `0xb`x1

  Sample call-site arg setups:
  - `0x00426779` -> ecx=mem:[esi+0x64]; [esp+0x0]=0xb; [esp+0x4]=mem:[esi+0x11c]; [esp+0x8]=mem:[esi+0x94]
  - `0x004267fb` -> ecx=mem:[esi+0xd0]; [esp+0x0]=mem:dword ptr [esi + 0x68]; [esp+0x4]=mem:[esi+0x64]; [esp+0x8]=mem:[esi+0x68]
  - `0x00427447` -> [esp+0x0]=mem:dword ptr [esi + 0xd4]; [esp+0x4]=mem:[esi+0xd0]; [esp+0x8]=mem:[esi+0xd4]

### 0x00413440  **DISPATCHER_24**  _(role: DISPATCH)_

- Call-site count in loop body: **1**  
- First call VA: `0x004267a8`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).
- Common immediate push args: `0xb`x1

  Sample call-site arg setups:
  - `0x004267a8` -> ecx=mem:[esi+0x64]; [esp+0x0]=mem:[esi+0xb8]; [esp+0x4]=mem:[esi+0x94]

### 0x0040a2a0  **LOGGER**  _(role: LOG)_

- Call-site count in loop body: **1**  
- First call VA: `0x00426e19`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).

  Sample call-site arg setups:
  - `0x00426e19` -> [esp+0x0]=mem:dword ptr [esi + 0x38]; [esp+0x4]=mem:[esi+0xe0]

### 0x00428c30  **LIST34_INS**  _(role: VECTOR_INSERT)_

- Call-site count in loop body: **2**  
- First call VA: `0x00426ff6`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).

  Sample call-site arg setups:
  - `0x00426ff6` -> ecx=mem:[esi+0xd0]; [esp+0x0]=rec_ptr; [esp+0x4]=mem:[esi+0x120]
  - `0x004272c7` -> ecx=mem:[esi+0xd0]; [esp+0x0]=rec_ptr; [esp+0x4]=mem:[esi+0x120]

### 0x00428fc0  **LIST38_INS**  _(role: VECTOR_INSERT)_

- Call-site count in loop body: **1**  
- First call VA: `0x00427470`
- Record offsets fed as args: (args all came via register or stack-only; no direct `[rec+N]` read in the arg-setup window)
- Return value: not stored back into the record directly in the post-call window (consumed by an immediate conditional / live register copy; typical of allocator return feeding the next stage without record persistence).

  Sample call-site arg setups:
  - `0x00427470` -> ecx=mem:[esi+0x70]; [esp+0x0]=reg:ecx; [esp+0x4]=mem:[esi+0xb8]

## Record-to-event ratio confirmation

- Dispatcher (0x413440) calls in the entire loop body: **1**
- Dispatcher call VAs: `0x004267a8`
- **Confirmed: one work-item record = one telemetry event.** The main loop invokes the 24-event dispatcher exactly once per iteration, and every per-record allocate/copy/format/insert stage feeds into that single dispatch. The 24 downstream event IDs enumerated by Stage 63 are selected inside `0x413440` based on the record's type field, not by a dispatch-count multiplier in this loop.

## Summary

- Stages labeled: **13**
- ALLOCATE stages: 1
- COPY stages: 3
- FORMAT stages: 1
- MAP_INSERT stages: 1
- VECTOR_INSERT stages: 3
- COMPOSITE stages: 1
- DISPATCH stages: 1
- LOG stages: 1
- CLEANUP stages: 1
- Record-to-event ratio: **1:1** (record : dispatcher calls)
