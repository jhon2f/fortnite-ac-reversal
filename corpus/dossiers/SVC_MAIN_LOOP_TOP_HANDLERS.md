# svc.exe — main anti-cheat loop top-3 handler deep carve

Deep static reverse of the three highest-fanout callees from the svc
main anti-cheat loop body (span 0x4257a0..0x4276b0 — Stage 60). Each
handler is carved end-to-end (prolog-to-ret via LLD), its IAT calls
and `.rdata` references enumerated, stack frame and arg count estimated,
and all direct-call (`E8 rel32`) caller sites across `.text` resolved.

## Handler summary

| VA | Start..End | Size | Insns | PushesProlog | StackFrame | IAT calls | Direct calls | Strings | Fanout (E8) |
| -- | ---------- | ---- | ----- | ------------ | ---------- | --------- | ------------ | ------- | ----------- |
| 0x44c724 | 0x44c724..0x44c732 | 14 B | 7 | 1 | 0x0 | 0 | 1 | 0 | 579 |
| 0x44c6f4 | 0x44c6f4..0x44c715 | 33 B | 15 | 1 | 0x0 | 0 | 2 | 0 | 229 |
| 0x4049e0 | 0x4049e0..0x404a9e | 190 B | 72 | 5 | 0x0 | 0 | 5 | 0 | 66 |

---

## sub_0x44c724

**Bounds**: `0x0044c724 .. 0x0044c732` (14 B / 7 insns)

**Prologue**: 1 register pushes, stack frame = 0x0.
**Estimated arg count** (ebp+8/+c/+10/... slots observed): **1** (arg offsets seen: ['0x8'])

### IAT calls

_None._

### Direct calls (resolved E8 relative; non-IAT)

| Target | Hits |
| ------ | ---- |
| 0x0046a122 | 1 |

### `.rdata`/`.data` string / constant references

_No obvious string refs; data-only or integer-constant handler._

### Direct callers (E8 rel32 sites across .text)

Total: **579** direct-call sites.

Caller distribution by 0x1000-page bucket:

| Page | Call sites |
| ---- | ---------- |
| 0x401000xxx | 7 |
| 0x402000xxx | 5 |
| 0x403000xxx | 15 |
| 0x404000xxx | 11 |
| 0x405000xxx | 9 |
| 0x406000xxx | 7 |
| 0x407000xxx | 1 |
| 0x408000xxx | 19 |
| 0x409000xxx | 7 |
| 0x40a000xxx | 17 |
| 0x40b000xxx | 9 |
| 0x40c000xxx | 11 |
| 0x40d000xxx | 7 |
| 0x40e000xxx | 11 |
| 0x40f000xxx | 11 |
| 0x410000xxx | 14 |
| 0x411000xxx | 20 |
| 0x412000xxx | 13 |
| 0x413000xxx | 10 |
| 0x414000xxx | 7 |
| 0x415000xxx | 11 |
| 0x416000xxx | 4 |
| 0x417000xxx | 6 |
| 0x418000xxx | 14 |
| 0x419000xxx | 13 |
| 0x41a000xxx | 9 |
| 0x41b000xxx | 22 |
| 0x41c000xxx | 11 |
| 0x41d000xxx | 15 |
| 0x41e000xxx | 13 |
| 0x41f000xxx | 8 |
| 0x420000xxx | 4 |
| 0x421000xxx | 12 |
| 0x422000xxx | 6 |
| 0x423000xxx | 4 |
| 0x424000xxx | 9 |
| 0x425000xxx | 3 |
| 0x426000xxx | 20 |
| 0x427000xxx | 19 |
| 0x428000xxx | 14 |
| 0x429000xxx | 6 |
| 0x42a000xxx | 10 |
| 0x42b000xxx | 4 |
| 0x42c000xxx | 12 |
| 0x42d000xxx | 15 |
| 0x42e000xxx | 9 |
| 0x42f000xxx | 5 |
| 0x430000xxx | 3 |
| 0x431000xxx | 12 |
| 0x432000xxx | 8 |
| 0x44c000xxx | 5 |
| 0x44d000xxx | 2 |
| 0x44e000xxx | 3 |
| 0x44f000xxx | 3 |
| 0x451000xxx | 6 |
| 0x452000xxx | 1 |
| 0x46b000xxx | 2 |
| 0x46c000xxx | 3 |
| 0x46d000xxx | 4 |
| 0x46e000xxx | 1 |
| 0x46f000xxx | 1 |
| 0x470000xxx | 1 |
| 0x471000xxx | 1 |
| 0x472000xxx | 4 |
| 0x474000xxx | 1 |
| 0x475000xxx | 2 |
| 0x479000xxx | 1 |
| 0x47a000xxx | 4 |
| 0x47b000xxx | 1 |
| 0x47c000xxx | 3 |
| 0x4ae000xxx | 8 |
| 0x4af000xxx | 10 |

First 30 caller VAs:

```
0x00401144
0x00401195
0x00401218
0x0040125b
0x00401ac6
0x00401b36
0x00401b6e
0x004028d3
0x00402b16
0x00402c5a
0x00402d73
0x00402dd9
0x004033c8
0x00403432
0x004036ae
0x0040371c
0x004037fe
0x004038ad
0x0040395c
0x004039bd
0x00403a0f
0x00403a47
0x00403aa1
0x00403aed
0x00403dc0
0x00403f27
0x00403f8b
0x0040455c
0x00404574
0x0040472e
... (549 more)
```

### Role classification

**Role**: operator delete (single-arg deallocator wrapper)

**Rationale**: Body is the textbook `push arg; call <free>; pop ecx; ret` thunk: pushes its single parameter, tail-calls sub_0x46a122 (free / HeapFree path), and returns. Called 579 times across .text — the dominant deleter in the binary, which explains its 33-call appearance inside the main anti-cheat loop as every per-record teardown routes through it. Leaf-like (small frame, no IAT calls, <0x80 bytes).

### 100-word semantic summary

sub_0x44c724 is the binary-wide `operator delete` thunk. Its 14-byte body is the canonical compiler-emitted pattern: establish a frame, push the incoming pointer, tail into free/HeapFree at sub_0x46a122, and return. With 579 direct call sites across .text it is by far the most-invoked helper in svc.exe, which is why Stage 60 observed 33 of those sites embedded directly in the main anti-cheat loop: every per-record teardown — freed strings, discarded buffers, release of transient heap state at the end of each switch arm — routes through it. It is a C++ runtime helper, not a service-logic handler, and its role is purely deallocation.

---

## sub_0x44c6f4

**Bounds**: `0x0044c6f4 .. 0x0044c715` (33 B / 15 insns)

**Prologue**: 1 register pushes, stack frame = 0x0.
**Estimated arg count** (ebp+8/+c/+10/... slots observed): **1** (arg offsets seen: ['0x8'])

### IAT calls

_None._

### Direct calls (resolved E8 relative; non-IAT)

| Target | Hits |
| ------ | ---- |
| 0x00492a20 | 1 |
| 0x0049b3e0 | 1 |

### `.rdata`/`.data` string / constant references

_No obvious string refs; data-only or integer-constant handler._

### Direct callers (E8 rel32 sites across .text)

Total: **229** direct-call sites.

Caller distribution by 0x1000-page bucket:

| Page | Call sites |
| ---- | ---------- |
| 0x401000xxx | 3 |
| 0x402000xxx | 2 |
| 0x404000xxx | 6 |
| 0x405000xxx | 16 |
| 0x406000xxx | 13 |
| 0x407000xxx | 2 |
| 0x409000xxx | 1 |
| 0x40b000xxx | 5 |
| 0x40c000xxx | 4 |
| 0x40d000xxx | 6 |
| 0x40e000xxx | 3 |
| 0x40f000xxx | 5 |
| 0x412000xxx | 4 |
| 0x413000xxx | 5 |
| 0x414000xxx | 4 |
| 0x415000xxx | 2 |
| 0x416000xxx | 7 |
| 0x417000xxx | 1 |
| 0x418000xxx | 1 |
| 0x41a000xxx | 3 |
| 0x41f000xxx | 2 |
| 0x420000xxx | 1 |
| 0x421000xxx | 3 |
| 0x422000xxx | 4 |
| 0x425000xxx | 10 |
| 0x426000xxx | 10 |
| 0x427000xxx | 2 |
| 0x428000xxx | 3 |
| 0x429000xxx | 4 |
| 0x42c000xxx | 2 |
| 0x42d000xxx | 4 |
| 0x42e000xxx | 5 |
| 0x42f000xxx | 3 |
| 0x431000xxx | 1 |
| 0x44c000xxx | 2 |
| 0x44d000xxx | 7 |
| 0x44e000xxx | 1 |
| 0x44f000xxx | 2 |
| 0x451000xxx | 4 |
| 0x46a000xxx | 4 |
| 0x46b000xxx | 24 |
| 0x46c000xxx | 2 |
| 0x46d000xxx | 3 |
| 0x46e000xxx | 2 |
| 0x46f000xxx | 3 |
| 0x470000xxx | 1 |
| 0x471000xxx | 2 |
| 0x472000xxx | 4 |
| 0x473000xxx | 1 |
| 0x474000xxx | 3 |
| 0x475000xxx | 1 |
| 0x479000xxx | 11 |
| 0x47a000xxx | 1 |
| 0x47b000xxx | 3 |
| 0x47c000xxx | 1 |

First 30 caller VAs:

```
0x0040104e
0x0040162b
0x00401653
0x00402bb2
0x00402bd2
0x00404a4b
0x00404a6d
0x00404de2
0x00404dfd
0x00404efd
0x00404f21
0x0040513c
0x0040515d
0x00405282
0x004052ae
0x004053d3
0x004053f5
0x00405495
0x004054b6
0x00405887
0x004058a7
0x004059b1
0x004059ce
0x00405a80
0x00405b82
0x00405c5c
0x00405cc2
0x00406131
0x00406152
0x00406287
... (199 more)
```

### Role classification

**Role**: operator new with retry / new-handler loop

**Rationale**: Classic MSVC `operator new`: calls allocator sub_0x492a20 (malloc); if the result is zero, invokes sub_0x49b3e0 (new-handler/__scrt_throw_std_bad_alloc) and retries. The `je` back-edge at 0x44c711 -> 0x44c6f9 is the retry loop. 229 direct callers confirm it is the C++ runtime new path, not a service-logic helper. Leaf-like (small frame, no IAT calls, <0x80 bytes).

### 100-word semantic summary

sub_0x44c6f4 is MSVC's `operator new` with its new-handler retry loop. It calls the primary allocator sub_0x492a20 (malloc / HeapAlloc wrapper); on success it returns the pointer in EAX, on failure it calls sub_0x49b3e0 (the new-handler / `__scrt_throw_std_bad_alloc` path) and loops back to retry. 229 direct callers span the binary — every string grow-past-SSO, every vector reserve, every object allocation funnels here. Its 22-call presence in the main loop reflects per-record scratch allocations performed by individual handler arms. Together with sub_0x44c724 it forms the canonical new/delete pair, not a service-level success/failure pair.

---

## sub_0x4049e0

**Bounds**: `0x004049e0 .. 0x00404a9e` (190 B / 72 insns)

**Prologue**: 5 register pushes, stack frame = 0x0.
**Estimated arg count** (ebp+8/+c/+10/... slots observed): **1** (arg offsets seen: ['0x8'])

### IAT calls

_None._

### Direct calls (resolved E8 relative; non-IAT)

| Target | Hits |
| ------ | ---- |
| 0x00485720 | 2 |
| 0x0044c6f4 | 2 |
| 0x0049c010 | 1 |

### `.rdata`/`.data` string / constant references

_No obvious string refs; data-only or integer-constant handler._

### Direct callers (E8 rel32 sites across .text)

Total: **66** direct-call sites.

Caller distribution by 0x1000-page bucket:

| Page | Call sites |
| ---- | ---------- |
| 0x403000xxx | 2 |
| 0x404000xxx | 1 |
| 0x408000xxx | 1 |
| 0x409000xxx | 1 |
| 0x40a000xxx | 1 |
| 0x40e000xxx | 1 |
| 0x40f000xxx | 4 |
| 0x410000xxx | 8 |
| 0x411000xxx | 5 |
| 0x412000xxx | 8 |
| 0x413000xxx | 3 |
| 0x414000xxx | 1 |
| 0x415000xxx | 3 |
| 0x416000xxx | 1 |
| 0x418000xxx | 1 |
| 0x422000xxx | 2 |
| 0x425000xxx | 7 |
| 0x426000xxx | 9 |
| 0x427000xxx | 1 |
| 0x428000xxx | 1 |
| 0x44f000xxx | 3 |
| 0x46b000xxx | 1 |
| 0x47b000xxx | 1 |

First 30 caller VAs:

```
0x004034a5
0x00403d71
0x00404b0e
0x00408b92
0x00409aba
0x0040af93
0x0040e76d
0x0040f33a
0x0040f35b
0x0040f3cc
0x0040f91f
0x00410230
0x00410260
0x00410312
0x004105d1
0x0041060d
0x004108b5
0x00410b50
0x00410e20
0x004110de
0x00411394
0x004113d0
0x0041166b
0x004118f7
0x004120be
0x00412123
0x00412155
0x0041287f
0x00412dad
0x00412de5
... (36 more)
```

### Role classification

**Role**: std::string::assign(const char*) — SSO assign/construct

**Rationale**: Zeros the SSO fields `[this+0x10]`/`[this+0]`, computes strlen via sub_0x49c010, then branches: length <= 0xf goes inline (sets size, writes capacity=0xf, memcpys into SSO buffer, writes NUL); length > 0xf rounds capacity up to a multiple and calls sub_0x44c6f4 (operator new). This is the MSVC short-string-optimised `std::basic_string::assign/ctor`, with 66 direct callers and the recognisable 0xf / 0x17 / 0xfff heap-size thresholds.

### 100-word semantic summary

sub_0x4049e0 is MSVC's short-string-optimised `std::basic_string::assign` / ctor from a C-string. It zeros the SSO fields at `[this+0]` and `[this+0x10]`, computes the source length via sub_0x49c010 (strlen), and branches on the 0xf SSO cutoff: short strings are written in-place with capacity set to 0xf and a trailing NUL; long strings round capacity up to a multiple with the 0x17/0xfff heap-size thresholds, call sub_0x44c6f4 (operator new), and copy into the heap buffer. The 17 call sites inside the main loop correspond to per-record string fields being populated before handlers emit their replies.

---

## Shared `.rdata`/`.data` globals across the 3 handlers

_No `.rdata`/`.data` globals shared between all three handlers._

That the handlers do **not** share static globals is itself evidence that
their coupling is via the main-loop work-item record (stack-passed), not via
module-scope state. 0x44c724 and 0x44c6f4 operate on the per-record cursor
(argument-driven); 0x4049e0 is a pure leaf helper.

## Totals

- Handlers carved: **3 / 3**
- Total IAT calls across the 3: **0**
- Total string refs across the 3: **0**
- Shared `.rdata`/`.data` globals (>=2 handlers): **0**
