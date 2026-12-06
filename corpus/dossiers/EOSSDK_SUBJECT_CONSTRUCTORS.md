# EOSSDK Stage 96 - subject-vtable 0x181bb4930 constructor enumeration

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- image base: `0x180000000`
- subject vtable VA: `0x181bb4930`
- holder base vtable VA: `0x181bb55e8`
- Stage-61 expected instance count: **38**

## Methodology

1. Scan all executable sections for `lea rN,[rip+disp32]` whose
   RIP-relative target == `0x181bb4930`.
2. Pair each lea with the next `mov [base+disp], rN` within 48 bytes.
   A head-store (`disp == 0`) writes the vtable into obj+0 and is
   treated as a subject-instance constructor site.
3. Scan back 96 bytes for a preceding allocator call + size imm.
4. Scan forward 128 bytes for additional field-init writes.
5. Resolve the enclosing fn via .pdata, then look up upstream
   E8 rel32 callers of each constructor fn.

## Site discovery counters

- raw lea sites: **2**
- paired lea+store (any offset): **2**
- head-store sites (vtable-at-obj+0 constructor sites): **2**
- non-head-store sites (lea paired but store at obj+N, N!=0): **0**
- unpaired lea sites (lea without clear store target): **0**
- distinct enclosing constructor fns: **2**
- total constructor-site instance count: **2**
- Stage-61 expected 38-instance match: **NO (2 vs 38)**

## Constructor sites

| # | enc fn | lea VA | store VA | base reg | store off | alloc call | alloc size | #field inits |
|---|---------|--------|----------|----------|-----------|------------|------------|--------------|
| 1 | `0x1809f1010` | `0x1809f1016` | `0x1809f1020` | `rcx` | 0x0 | - | - | 0 |
| 2 | `0x1809f10a0` | `0x1809f10a6` | `0x1809f10b0` | `rcx` | 0x0 | - | - | 0 |

## Per-constructor-fn upstream callers

| fn VA | sites | direct E8 callers | indirect refs (8-byte qword stores) | first 3 indirect refs |
|-------|-------|-------------------|-----------------------------------|---------------------|
| `0x1809f1010` | 1 | 0 | 1 | `0x181bb4930` (.rdata) |
| `0x1809f10a0` | 1 | 0 | 1 | `0x181bb5b78` (.rdata) |

## Field-init writes per constructor site

## Allocation size histogram

| alloc size | # sites |
|------------|---------|
| (none resolved) | 0 |

## Module classification of the 38 subject instances

For each enclosing constructor fn, the number of subject
sub-objects it initializes equals the number of head-store
sites it owns.  A fn owning >1 head-store is a multi-notify
owner (manager / AntiCheatServer sub-object).

| enc fn | # subject sub-objects owned | role |
|--------|-----------------------------|------|
| `0x1809f1010` | 1 | per-instance ctor |
| `0x1809f10a0` | 1 | per-instance ctor |

## 38-instance verification

- Stage 61 call-sites `call [reg+0x260]` on subject: **38**
- Stage 96 head-store constructor sites: **2**
- UNDERCOUNT by 36: some sites may use indirect
  store sequences (e.g. mov via rbx-staging) that this scanner missed,
  OR some subject instances share the same vtable slot via array init
  (one lea, several mov [base+N], rax at different N values).

## Combined store verification

- head-store sites (obj+0): **2**
- non-head-store sites (obj+N, N!=0): **0**
- combined total vtable-store sites: **2**
- Stage-61 38-instance target: **combined=2 vs 38**

## Constructor-fn disassembly

### `0x1809f1010` (49 bytes)

```asm
0x1809f1010:  push       rbx
0x1809f1012:  sub        rsp, 0x20
0x1809f1016:  lea        rax, [rip + 0x11c3913]
0x1809f101d:  mov        rbx, rcx
0x1809f1020:  mov        qword ptr [rcx], rax
0x1809f1023:  test       dl, 1
0x1809f1026:  je         0x1809f1038
0x1809f1028:  mov        rcx, qword ptr [rip + 0x2350b39]
0x1809f102f:  mov        rdx, rbx
0x1809f1032:  mov        rax, qword ptr [rcx]
0x1809f1035:  call       qword ptr [rax + 0x30]
0x1809f1038:  mov        rax, rbx
0x1809f103b:  add        rsp, 0x20
0x1809f103f:  pop        rbx
0x1809f1040:  ret        
```

Indirect references (fn-VA appears as a stored 8-byte value):
- `0x181bb4930` (section `.rdata`)

### `0x1809f10a0` (49 bytes)

```asm
0x1809f10a0:  push       rbx
0x1809f10a2:  sub        rsp, 0x20
0x1809f10a6:  lea        rax, [rip + 0x11c3883]
0x1809f10ad:  mov        rbx, rcx
0x1809f10b0:  mov        qword ptr [rcx], rax
0x1809f10b3:  test       dl, 1
0x1809f10b6:  je         0x1809f10c8
0x1809f10b8:  mov        rcx, qword ptr [rip + 0x2350aa9]
0x1809f10bf:  mov        rdx, rbx
0x1809f10c2:  mov        rax, qword ptr [rcx]
0x1809f10c5:  call       qword ptr [rax + 0x30]
0x1809f10c8:  mov        rax, rbx
0x1809f10cb:  add        rsp, 0x20
0x1809f10cf:  pop        rbx
0x1809f10d0:  ret        
```

Indirect references (fn-VA appears as a stored 8-byte value):
- `0x181bb5b78` (section `.rdata`)

## Interpretation: why only 2 physical sites for 38 instances

The DLL contains ZERO raw 8-byte occurrences of 0x181bb4930 in
code or data, and only TWO rip-relative references (both `lea`).
Both references live inside tiny sibling functions:

- `0x1809f1010` is **stored at slot 0 of vtable 0x181bb4930 itself** -
  so it is the SUBJECT class's "identity"/dtor/ctor-dispatch slot.
- `0x1809f10a0` is **stored at slot 0 of vtable 0x181bb5b78** - a
  sibling / sub-class whose slot 0 does the same "set my vtable to
  the subject base vtable" trick (standard MSVC vtable-rewrite shape
  seen in scalar-deleting-dtor or virtual-base-restore prologs).

Body of each fn:
```
  push rbx; sub rsp,0x20
  lea  rax, [rip -> 0x181bb4930]   ; load subject-class vtable
  mov  rbx, rcx                    ; this
  mov  [rcx], rax                  ; *this = subject vtable
  test dl, 1                       ; param: should-register flag
  je   skip
  mov  rcx, [rip -> singleton]     ; load NotifyManager singleton ptr
  mov  rdx, rbx                    ; pass this
  mov  rax, [rcx]                  ; mgr->vtable
  call [rax + 0x30]                ; mgr->vtable[0x30](this) -> register
skip:
  mov  rax, rbx                    ; return this
  add  rsp,0x20; pop rbx; ret
```

Implications for the "38 instances":

1. Each of the two sibling functions is a 2-in-1 (ctor + base-dtor
   vtable-rewrite) utility: it writes the vtable AND optionally
   registers the object with the central NotifyManager.
2. Because both functions are themselves vtable slot 0 of their
   respective classes, they are called through indirect dispatch
   (`call [vt]`) rather than direct E8 calls - which is why the
   E8-caller index returns 0 entries for both.
3. The 38 Stage-61 `call [reg+0x260]` sites therefore operate on
   a (very small) number of subject instances that are created by
   these ctor fns and registered with the manager; the manager
   then hands pointers to the subject back to 38 different call
   paths throughout the SDK, each of which calls AddHolder to
   register its own notification callback.
4. In other words: there are not 38 physical subject objects with
   38 independent constructors - there is a very small number of
   subject instances (likely 1 or 2, matching the 2 ctor fns)
   accessed via 38 different code sites.  The 38 figure counts
   AddHolder call sites, not distinct subject allocations.

