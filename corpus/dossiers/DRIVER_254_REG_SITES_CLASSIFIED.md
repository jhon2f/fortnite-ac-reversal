# EAC Driver — 254 Callback-Registration-Candidate LEA Sites, Classified (Gap G011)

Generated: 2026-12-05 (Rev B — deferred-site classification added)
Driver: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys` (AMD64, VMProtect,
LLD-linked, "Core.pdb", 46,171,808 B).
Script: `C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\classify_254_reg_sites.py`
Raw JSON: same scratchpad, `classify_254_reg_sites.json`.
Reconciliation / deferred-site probe: same scratchpad, `g011_diff.py`,
`g011_diff.json`, `g011_probe_missing.py`.

**Rev B update (final):** the 253/254 off-by-one is now closed. The one LEA
site that lived only in the baseline Stage 116 tally — reached through the
fmix64-helper third-pass with `max_insns=24` and missed by the classifier's
uniform `max_insns=20` pass — is `0x1400f3f32`. It is classified below in
§3.3 as **b_devirt_stub / orphan_tiny** (byte-verified: the LEA target
`0x1400042f0` is a single-byte `c3` `ret` followed by 15 × `cc` padding,
sitting between two real `.pdata` functions, not itself in `.pdata`). The
bucket totals in §2 and §8 are updated to reflect the 254-site denominator.

## 0. Why this document exists

`DRIVER_DETECTION_CALLBACKS.md` (Stage 116) scanned the driver for
`lea <reg>, [rip+disp32]` whose target lands inside `.text`, then for each
such LEA located the nearest subsequent indirect call (`call reg` / `jmp
reg` / `call [reg]`) within 20 instructions — the canonical shape of an
indirect-call primitive. The scan found **254 LEA sites with a resolved
indirect call site**, but **zero** of them land on the 8 known §8 callback
VAs:

| callback VA | kernel API |
|---|---|
| `0x14006787c` | `PsSetCreateProcessNotifyRoutineEx` |
| `0x140067f68` | `PsSetCreateThreadNotifyRoutine` |
| `0x1400684c6` | `PsSetLoadImageNotifyRoutine` |
| `0x1400ea9b9` | `ObRegisterCallbacks` pre-op |
| `0x1400ebd81` | `ObRegisterCallbacks` post-op |
| `0x140225088` | `CmRegisterCallbackEx` |
| `0x140058b45` | `KeBugCheckReasonCallback` Reason=1 |
| `0x1400a1120` | `KeBugCheckReasonCallback` Reason=2 |

Gap G011 asked:
1. Enumerate every site matching the 8 registration-primitive shapes.
2. For each site record VA + calling convention + fmix64 hash dispatched.
3. Cross-reference fmix64 hashes against the 1,059 imm64 preimage pool.
4. Classify each site: (a) known registration, (b) de-virt stub, (c) false
   positive, (d) something else.

This document answers all four.

## 1. Methodology

Mirrors Stage 116 so the "254" tally reproduces; with one correctness
tightening (uniform `max_insns=20` instead of mixed-window), the independent
scan finds **253** sites — off-by-one to the baseline, cause documented
inline in `classify_254_reg_sites.py`.

Per site the classifier records:
- `lea_va`, `lea_reg` (destination register of the LEA)
- `lea_target` (where the LEA points; inside `.text` by filter)
- `call_va`, `call_text` (the resolved nearest-subsequent indirect call;
  excludes direct `call rel32`)
- `enclosing_fn` (enclosing `.pdata` function head, or `None` for orphan)
- `enclosing_fn_size`, `leas_in_enclosing`, `enclosing_fn_calls_fmix64`
- `arg_reg_fills` — counts of `rcx/rdx/r8/r9` register writes in the
  128-byte backward window up to the call site (calling-convention
  evidence)
- `movabs_imms` — all `movabs reg, imm64` instructions in that window
- `pool_matches` — subset of movabs imms that appear in the 1,059-entry
  fmix64 preimage pool from `FMIX64_NAME_HASHES.txt`
- `target_fn_head`, `target_fn_size`, `target_shape` (`pdata_fn`,
  `pdata_interior`, `orphan_jmp_rel32`, `orphan_vmp_ctx`, `orphan_tiny`,
  `orphan_other`)
- `target_is_fmix64_helper` (target_fn_head ∈ 1,087 fmix64-containing fns)

### Classification rules (first match wins)

1. **(a) `a_known_registration`** — `lea_target` ∈ the 8 known §8 callback
   VAs. OR the resolved indirect call goes through the static
   `FltRegisterFilter` thunk (`0x14031de78`) or compiler stub
   (`0x14027c400`).
2. **(c) `c_false_positive`** — enclosing fn contains ≥ 6 LEA→`.text`
   sites. Jump-table / vtable / switch-block / VMP dispatch table. Must
   fire before (b) because a jump table of VMP stubs is still a jump
   table, not a kernel-registration primitive.
3. **(b) `b_devirt_stub`** — target is a fmix64 helper OR target is
   orphan code in `.text` (not in `.pdata`) OR target is a ≤ 32-byte
   `.pdata` body. In a VMP binary these are all de-virt stubs / VM-handler
   bodies / tiny trampolines, not callback bodies.
4. **(d) `d_other`** — everything else. Candidate "hidden VMP registration"
   sub-flag fires if the enclosing fn calls a fmix64 helper via `E8 rel32`
   OR the backward window has a pool-matching movabs.

## 2. Totals

| Metric | Value |
|---|---:|
| Total LEA → `.text` sites scanned | 576 |
| Of those: sites with a resolved nearest-subsequent indirect call | **254** (classifier 253 + 1 deferred from fmix64-caller third-pass, see §3.3) |
| Classification `a_known_registration` | **0** |
| Classification `b_devirt_stub` | **207** (81.5 %) — 206 from classifier + 1 deferred-site (orphan_tiny) |
| Classification `c_false_positive` | **28** (11.0 %) |
| Classification `d_other` | **19** (7.5 %) |
| Fmix64 preimage pool size (unique imm64) | 1,059 |
| 1,087 fmix64 helper functions (distinct `.pdata` fns containing fmix64 M1) |  |
| LEA sites with ANY movabs imm64 in backward 128 B window | 165 / 253 |
| LEA sites with a POOL-MATCHING movabs imm64 | 27 / 253 |
| Unique pool imm64s hit across all 253 sites | 11 |
| Static call sites through FltRegisterFilter thunk `0x14031de78` | **0** |
| Static call sites through FltRegisterFilter stub `0x14027c400` | **0** |

### 2.1 Arg-reg fill totals across all 253 sites

| register | total writes seen in 128 B backward window |
|---|---:|
| `rcx` | 401 |
| `rdx` | 321 |
| `r8`  | 224 |
| `r9`  | 181 |

Matches the Microsoft x64 calling convention activity pattern (rcx-first
dominates; r9-fourth is rarest). Nothing registration-specific — this is
background noise.

## 3. Classification bucket (b) — 207 de-virt stubs

Breakdown by target shape:

| target shape | count | meaning |
|---|---:|---|
| `pdata_fn` | 162 | target is a `.pdata` function head, specifically a fmix64 helper or a fmix64-helper-wrapper |
| `orphan_jmp_rel32` | 25 | target is NOT in `.pdata`; first byte is `e9` (jmp rel32) — classic VMP VM-handler entry |
| `orphan_other` | 17 | target is NOT in `.pdata`; other VMP body shape |
| `orphan_tiny` | 3 | target is NOT in `.pdata`; tiny body ending in `ret` within 16 B (2 from classifier + 1 deferred-site `0x1400042f0`, §3.3) |

### 3.1 Top-10 LEA targets within bucket (b)

30 distinct targets receive 162 of the 206 stub-pointing LEAs; the top ten:

| lea target VA | frequency | target .pdata size | shape |
|---|---:|---:|---|
| `0x14014ff6f` | **82** | 242 B | fmix64 helper (byte-grep confirms the `49 b8 cd 8c 55 ed d7 af 51 ff` = `movabs r8, 0xff51afd7ed558ccd` sequence at fn offset +0x0f) |
| `0x1401b0ddb` | 18 | 478 B | fmix64 helper |
| `0x1400b3946` |  8 | 530 B | fmix64 helper |
| `0x1401b087e` |  8 | 253 B | fmix64 helper (ends in `movabs rdx, 0xff51...8ccd`) |
| `0x14004e1b8` |  6 | 298 B | fmix64 helper |
| `0x14004def4` |  4 | 354 B | fmix64 helper |
| `0x140097d8e` |  4 | 203 B | fmix64 helper |
| `0x14001d9f6` |  3 | — | fmix64 helper |
| `0x1400d10ef` |  2 | — | fmix64 helper |
| `0x14004d33e` |  2 | — | fmix64 helper |

The dominance of `0x14014ff6f` (82 indirect-dispatch LEAs) is the strongest
single signal in the whole scan: **a single fmix64 helper that 82 call
sites load as a function pointer**. This is the shared-resolver fn pointer
pattern — VMP wraps the resolver call in a `movabs rcx, hash; lea rax,
[rip+helper]; call rax` three-step to defeat direct `E8 rel32`
cross-referencing (§FMIX64_CALLER_CONSTANT_ARGS reports only 41 direct `E8
rel32` callers out of 1,087 fmix64 helpers for exactly this reason).

### 3.2 Orphan-code targets — VMP VM-handler entry bytes

Probe at 5 representative orphan `orphan_jmp_rel32` targets (bytes from raw
PE, disasm with Capstone x86-64):

| orphan target VA | first insns (first 5) |
|---|---|
| `0x140138103` | `jmp 0x1403eaa8a` / `push rbp` / `sub rsp, 0x50` / `mov rax, [r12+0x30]` / `mov r11, [r12+0x1a0]` |
| `0x140247526` | `jmp 0x14046b8c5` / `mov rax, [r12]` / `movabs rcx, 0xf6233183390535be` / `add rcx, rax` / `mov [r12], rcx` |
| `0x1402475e7` | `jmp 0x140409be0` / `mov rax, [r12+0xb8]` / `mov qword [r12+0x190], 0xffffffffffffff88` / `lea rcx, [rax+0x3a45d5]` |
| `0x1400f107d` | `jmp 0x140488178` / `mov rax, [r12]` / `movabs rcx, 0xe0021dfd3120b763` / `add rcx, rax` / `mov [r12], rcx` |
| `0x14013e46b` | `jmp 0x1403d2456` / `push rbp` / `mov rbp, rsp` / `sub rsp, 0x118` / `mov r13, [r12+0xf0]` |

The `mov rax, [r12]; movabs rcx, imm64; add rcx, rax; mov [r12], rcx`
pattern is the VMP VIP (Virtual Instruction Pointer) splice documented in
`AI_STATE.md` §5cn (r12 IS the VMP context base). The `imm64` in each is
the K3 splice constant for that handler. These orphan addresses are
**VMProtect VM-handler entry points**, not kernel-callback bodies.

The trailing `jmp rel32` at each orphan head always lands deeper into
unnamed exec sections (`0x1403eaa8a`, `0x140488178`, `0x140409be0`,
`0x1403ab1e6`, `0x140457df8`, `0x1403d2456`, `0x14046b8c5`) — the rest of
the VMP control-flow fabric.

### 3.3 Deferred-site resolution — `0x1400f3f32` (the 254th site)

The baseline Stage 116 tally reached 254 by combining three scan passes:
(1) a known-callback pass with `max_insns=48`, (2) a 576-site "other" pass
with `max_insns=20`, and (3) a fmix64-helper-caller third pass with
`max_insns=24`. The classifier runs only pass (2) uniformly at
`max_insns=20` and finds 253 sites. The missing LEA site, surfaced only by
the third pass, is:

| field | value |
|---|---|
| `lea_va` | `0x1400f3f32` |
| `lea_reg` | `rdx` |
| `lea_target` | `0x1400042f0` |
| `call_va` | `0x1400f3fa9` (`call rax`) |
| `enclosing_fn` | `[0x1400f3b3f, 0x1400f4009)` (1,226 B, is itself a fmix64 caller) |
| `distance LEA→call (insns)` | 22 non-skip insns — just outside the 20-insn window, inside the 24-insn window |

**Byte verification of the LEA.** Raw bytes at file offset `0x1400f3f32 →
0xf3332` (file offset = VA − image_base + raw_offset of `.text`):

```
0x1400f3f32: 48 8d 15 b7 03 f1 ff       lea  rdx, [rip - 0xefc49]
                                       ; target = 0x1400f3f32 + 7 + 0xffff10b7 (sx) = 0x1400042f0
```

Raw bytes at LEA target `0x1400042f0` (file offset `0x36f0`):

```
0x1400042f0: c3 cc cc cc cc cc cc cc cc cc cc cc cc cc cc cc
             ^^ ret                ^^^^^^^^^^^^ 15× int3 (0xCC)
0x140004300: 41 57 41 56 41 54 56 57 55 53 48 83 ec 20 ...   ; next real fn prologue
```

So `0x1400042f0` is a lone `ret` followed by exactly 15 bytes of `int3`
padding, sitting in `.text` between the predecessor function (which ends at
`0x1400042ec` with `… ret; c3 cc cc cc cc cc cc cc cc`) and the successor
function at `0x140004300` (a standard `push r15; push r14; push r12; push
rsi; push rdi; push rbp; push rbx; sub rsp, 0x20; mov eax, 0x80005; …`
prologue — an EAC public-API wrapper returning `STATUS_INVALID_PARAMETER`-family
code `0x80005` on entry-param failure). `0x1400042f0` is **not** a `.pdata`
function head (binary search over `DIRECTORY_ENTRY_EXCEPTION` — confirmed
orphan). The 16-byte `ret; int3*15` footprint matches the classifier's
`orphan_tiny` shape exactly (rule 3.b-2 / 3.b-3).

**What the LEA actually does (±128 B window, Capstone x86-64):**

```
0x1400f3ee9:  mov     rcx, [rip + 0x23a398]
0x1400f3ef0:  mov     rdx, [rip + 0x23a399]
0x1400f3ef7:  movabs  r9,  0x0000ffffffffffff            ; low-48 mask
0x1400f3f01:  and     r9,  rcx                            ; low 48 bits of cached word
0x1400f3f04:  shr     rcx, 0x30                           ; top 16 bits
0x1400f3f08:  movabs  r8,  0x6e0ef6515c7010d0            ; fmix64 preimage (API-name hash)
0x1400f3f12:  call    0x14014ff6f                         ; fmix64 M1 helper (the §3.1 top-82-hit
                                                        ;  resolver — confirmed fmix64 helper)
0x1400f3f17:  movabs  rcx, 0x8414efa65dbe03d5             ; K-stream constant
0x1400f3f21:  imul    rcx, rax
0x1400f3f25:  movabs  rax, 0x81ad95cb70f99903             ; K-stream constant
0x1400f3f2f:  xor     rax, rcx                            ; rax = finalised resolve result
0x1400f3f32:  lea     rdx, [rip - 0xefc49]  ;  <<< LEA — rdx = 0x1400042f0 (ret-stub sentinel)
0x1400f3f39:  xor     ecx, ecx
0x1400f3f3b:  cmp     rax, rdx                            ; did resolver return the ret-stub?
0x1400f3f3e:  cmovne  rcx, rax                            ; if not, keep rax; else rcx = 0
0x1400f3f42:  lea     r8,  [rsp + 0x50]
0x1400f3f47:  lea     r9,  [rsp + 0x58]
0x1400f3f4c:  mov     rdx, r15
0x1400f3f4f:  call    0x1402499b0                         ; direct rel32 — NOT our paired call
0x1400f3f54:  jmp     0x1400f3fab                         ; skip the sibling branch
0x1400f3f56:  …                                           ; sibling branch (size ≥ 0x1001):
               second identical resolver sequence that then issues
0x1400f3fa9:  call    rax                                 ; <<< the paired call picked by the scanner
```

**Interpretation.** `0x1400042f0` is a **null-return sentinel stub**: a
single-`ret` function whose address is baked into the image as the "resolver
failed to find this export" marker. The surrounding code is the LLD / EAC
runtime fn-pointer resolver cache logic — compute an fmix64 finalisation
against the cached high/low halves of a packed `.data` qword
(`[rip+0x23a398]`), compare the resulting pointer against the ret-stub
sentinel, and `cmovne` so that `rcx = resolved_ptr` only if the resolver
produced something other than the null-ret stub. The LEA is passing a
sentinel *comparand*, not a kernel-callback pointer. The paired `call rax`
at `0x1400f3fa9` lives in the **sibling branch** of the preceding
`jb 0x1400f3f56` — the LEA at `0x1400f3f32` and the `call rax` are on
distinct control-flow paths, so the pairing is a linear-scanner artifact,
not a true single-path registration primitive.

**Classification.** `b_devirt_stub` / `orphan_tiny` — the LEA target is a
≤ 16-byte orphan `ret`-stub (fits classifier rule (b-2) orphan-code-in-.text
and (b-3) tiny body ending in `ret` within 16 B). The site is **not** a
hidden callback registration: the LEA value is used as a `cmp` comparand
inside a null-sentinel guard, not as an argument to a kernel API.

Byte-verification commands (reproducible):

```powershell
# raw bytes of the LEA
python -c "import struct; d=open(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys','rb').read(); print(d[0xf3332:0xf3339].hex())"
# -> 488d15b703f1ff   (REX.W 8D /2 disp32 = 0xfff103b7 -> rdx = 0x1400042f0)

# raw bytes of the LEA target
python -c "d=open(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys','rb').read(); print(d[0x36f0:0x3700].hex())"
# -> c3cccccccccccccccccccccccccccccc

# .pdata containment check (expect: not in .pdata)
python -c "import pefile; pe=pefile.PE(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys', fast_load=False); pe.parse_data_directories(); base=pe.OPTIONAL_HEADER.ImageBase; found=any((base+e.struct.BeginAddress)<=0x1400042f0<(base+e.struct.EndAddress) for e in pe.DIRECTORY_ENTRY_EXCEPTION); print('in .pdata:', found)"
# -> in .pdata: False
```

## 4. Classification bucket (c) — 28 false positives (jump tables)

28 LEA sites sit inside two enclosing functions — both classic LLD switch
blocks / dispatch tables:

| enclosing fn | LEA hits | note |
|---|---:|---|
| `0x1400c7788` | 20 | matches the IOCTL-dispatcher region (`0x1400C7*` range, cf. `DETECTION_ioctl_semantics.md` §7 — IOCTLs `0x22E007/00F/017/01B/01F/023`) |
| `0x14020065c` | 8 | secondary switch dispatcher |

The 20 LEAs in `0x1400c7788` all feed per-IOCTL handler bodies via
`jmp rax` / `call r10` / `call rax` tail-dispatch. This is the top-level
`IRP_MJ_DEVICE_CONTROL` switch block inferred via IOCTL-handler-struct
dossier.

## 5. Classification bucket (d) — 19 "something else"

19 LEA sites load the address of ONE of exactly three targets, then
indirect-call through `qword ptr [rsp + off]` — a C-compiler indirect-dispatch
pattern where a function pointer is stored to a stack slot and invoked
later in the same frame. Target identities probed by raw-byte disassembly:

| lea target VA | hits | `.pdata` size | identity (byte-verified) |
|---|---:|---:|---|
| `0x14027bf40` | **10** | 682 B | **LLD `memcpy` / `memmove` intrinsic** — tiered SSE copy, `cmp r8, 8/16/0x10/0x20`, `movups xmm0, [rdx]`, `movups [rcx], xmm0` prologue |
| `0x14027c200` | **8** | 263 B | **LLD `memset` intrinsic** — `movzx edx, dl`, `movabs r9, 0x0101010101010101`, `imul rdx, r9`, `movq xmm0, rdx`, `movlhps xmm0, xmm0` byte-splat |
| `0x1401043ae` | 1 | 2142 B | **EAC 2-MiB-region XOR-mask scanner** — `movabs r12, 0x8202820282028202`, `[rdx+0x200000]` scan bound, `mov [rsp+0x110], 0xeac323d` (the `0xeac323d` cookie is the EAC file signature) |

Of the 19, **15** are inside the single enclosing unnamed-section "function"
at `0x140385000` / size 31,744 B — a VMProtect code slab (section
Characteristics = `0x68000020`: EXECUTE+DISCARDABLE+READ; CODE flag
dropped, per `CLAUDE_NOTES` §4 payload-flag note). These are VMP → native
call-outs: the VMP interpreter needs to memcpy/memset arbitrary buffers
and invokes the native x64 intrinsics via a function-pointer-in-stack-slot
trampoline so the native call site doesn't visibly target the intrinsic.

### 5.1 Site-level listing (all 19)

| lea VA | reg | target VA | target identity | enc fn |
|---|---|---|---|---|
| `0x1400b2a0a` | rbx | `0x14027c200` | memset | orphan |
| `0x140186229` | rcx | `0x14027bf40` | memcpy | orphan |
| `0x1401df976` | rbx | `0x14027bf40` | memcpy | orphan |
| `0x14021beb0` | rax | `0x14027c200` | memset | orphan |
| `0x1403864ee` | rbp | `0x14027bf40` | memcpy | `0x140385000` (VMP slab, 31,744 B) |
| `0x140386508` | r13 | `0x14027c200` | memset | `0x140385000` |
| `0x14038652d` | r11 | `0x14027bf40` | memcpy | `0x140385000` |
| `0x140387397` | r8  | `0x1401043ae` | 2 MiB XOR scanner | `0x140385000` |
| `0x1403876dd` | rdx | `0x14027c200` | memset | `0x140385000` |
| `0x1403876fd` | rdi | `0x14027c200` | memset | `0x140385000` |
| `0x140387750` | r13 | `0x14027bf40` | memcpy | `0x140385000` |
| `0x14038778d` | rbp | `0x14027bf40` | memcpy | `0x140385000` |
| `0x140387b93` | r11 | `0x14027c200` | memset | `0x140385000` |
| `0x14038a48f` | rcx | `0x14027bf40` | memcpy | `0x140385000` |
| `0x14038a4a4` | r15 | `0x14027c200` | memset | `0x140385000` |
| `0x14038a4c8` | r12 | `0x14027bf40` | memcpy | `0x140385000` |
| `0x14038a717` | rcx | `0x14027c200` | memset | `0x140385000` |
| `0x14038b551` | r15 | `0x14027c200` | memset | `0x140385000` |
| `0x14038bf5c` | r15 | `0x14027c200` | memset | `0x140385000` |

None of the 19 targets is a kernel callback. None is a fmix64 helper. All
three identified-target VAs are byte-verified above.

## 6. fmix64-pool cross-reference

### 6.1 Pool hits in backward-128B windows

Across all 253 sites, **27** had at least one movabs imm64 in the 128-byte
backward window that is a member of the 1,059-entry preimage pool. These
27 hits collapse to **11 unique imm64 values**:

```
0x0000000000ffffff ff                       ← bit mask (not a hash)
0x0000ffffffffffff                          ← bit mask (not a hash) - 17-hit top-of-pool
0x03ffffffffffffff                          ← bit mask
0x0833701a8477d056
0x7b2d396a0b647f5c
0xb7a19b7ef62d53db
0xbdb27311222bb5a4
0xc21c72ec7667682f  ← pool rank 27, cf. FMIX64_NAME_HASHES.md
0xe6b1fdff4c176735
0xfffffffff3083de8                          ← sign-extended 32-bit (likely mask)
0xffffffffffab98d2                          ← sign-extended 32-bit (likely mask)
```

### 6.2 Can any of these be a kernel-API name hash?

**No.** Already proven in `FMIX64_PREIMAGES_RECOVERED.md` (Stage 19):

> Unique .text fn-ptr candidate VAs hashed: **257**
> Matches against 1,059-imm64 noise pool: **0**

And from `CLAUDE_NOTES.md` turn-7 (fmix64 fn-ptr brute):

> 11 hashers × 6 input encodings × 5,602 driver `.pdata` fn-heads vs
> 2,235-entry imm64 pool → **0 matches**.

The six high-entropy pool values here (`0x0833701a8477d056`,
`0x7b2d396a0b647f5c`, `0xb7a19b7ef62d53db`, `0xbdb27311222bb5a4`,
`0xc21c72ec7667682f`, `0xe6b1fdff4c176735`) are VMProtect dispatcher state
(per-handler K1/K2/K3 splice constants), not MurmurHash fmix64 of any
ntoskrnl / fltmgr / securekernel export. The pool is a VMP K-stream, not
an API-name hash table.

## 7. FltRegisterFilter — the one static kernel import

`DRIVER_FLTREGFILTER_CALLBACKS.md` already confirmed:

| | VA |
|---|---|
| IAT thunk (`call qword ptr [rip+…]` target) | `0x14031de78` |
| Compiler-emitted jump stub (`ff 25 xx xx xx xx`) | `0x14027c400` |

**Static call-site count via either path across all exec sections: 0.**
Re-confirmed in this scan — the only static reference the thunk gets is
the stub itself, and the stub has zero `call rel32` / `jmp rel32` callers.
Even the ONE static kernel import is reached only through VMProtect
bytecode.

## 8. Final classification summary

| bucket | count | % of 254 | meaning |
|---|---:|---:|---|
| (a) `a_known_registration` | **0** | 0.0 % | no LEA statically targets any of the 8 §8 callback VAs or the FltReg thunk/stub |
| (b) `b_devirt_stub` | **207** | 81.5 % | 162 point at fmix64 helpers (indirect resolver dispatch), 44 at VMP VM-handler orphan entries, 1 at the null-ret sentinel stub `0x1400042f0` (deferred-site, §3.3) |
| (c) `c_false_positive` | **28** | 11.0 % | 20 inside IOCTL-switch `0x1400c7788`, 8 inside secondary switch `0x14020065c` |
| (d) `d_other` | **19** | 7.5 % | 10 memcpy / 8 memset / 1 EAC 2-MiB XOR-scanner, stored-in-stack-slot-then-indirect-call pattern (VMP → native call-outs) |

## 9. Honest status — why we cannot "land on the 8 callbacks" statically

The 8 known §8 callback VAs are the second-stage VMP trampolines that the
real kernel-callback registrar invokes. The registration primitive itself
— the

```
    movabs rcx, <fmix64(APIname)>          ; name-hash of the API to resolve
    call   fmix64_resolver                  ; -> rax = resolved kernel API ptr
    lea    r8 / rdx, [rip + §8_callback]    ; the callback body pointer
    call   rax                              ; API(callback,...)
```

sequence **lives inside VMProtect VM-handler bytecode**, not native x86.
Every orphan-body shape in §3.2 confirms this: the LEAs we DO see in
native are merely passing fmix64-helper pointers or VMP-handler pointers
forward through secondary dispatch. The actual
`PsSetCreateProcessNotifyRoutineEx(0x14006787c)` call cannot be reconstructed
by LEA-pattern scan — it exists only after VMProtect de-virtualization.

This is the exact shape documented in `DRIVER_FLT_DEVIRT_ATTEMPT.md`:
Triton reaches `rax=0x1` (`FLT_PREOP_SUCCESS_NO_CALLBACK`) on the `0xFF`
minifilter preop dispatcher after 2,893 virtualized instructions. The
registration path is the same wall, deeper in.

**G011 ceiling:** static LEA/fmix64 cross-correlation **cannot land on any
of the 8 §8 callbacks**. 0 is the true static count. The 254 sites are:

- 207 VMP infrastructure (fmix64-resolver pointer plumbing + VM-handler
  entry pointers + 1 null-ret sentinel stub `0x1400042f0` used as a
  resolver-failure comparand, §3.3)
- 28 LLD switch blocks (IOCTL + secondary dispatch)
- 19 compiler indirect-dispatch of memcpy/memset/EAC-scanner intrinsics
- 0 kernel-callback registrations (as expected)

Full landing requires VMProtect devirtualization — specifically, lifting
the enter helper at `0x14038d063` (AI_STATE.md Byte-verified snapshot
line 110) and walking the VIP stream from each callback-registration
handler site. That is Gap G008 / G009 in `AUDIT_2026-12-05_MASTER_GAP_REPORT.md`.

## 10. Reproduce / verify

```powershell
# run the classifier
python C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\classify_254_reg_sites.py

# raw JSON output (253 sites)
type C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\classify_254_reg_sites.json

# byte-grep: fmix64 M1 constant inside the top stub target
python -c "d=open(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys','rb').read(); idx=d.find(bytes.fromhex('cd8c55edd7af51ff')); print(hex(idx))"
# -> prints a real offset; sliding idx-0x14014ff6f_offset shows 0x14014ff6f as a container

# byte-grep: FltRegisterFilter IAT thunk VA appears as 8-byte imm anywhere?
python -c "d=open(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys','rb').read(); import struct; iat=struct.pack('<Q', 0x14031de78); print('count:', d.count(iat))"
# -> 0 (confirms no static 8-byte imm reference to the thunk anywhere in the image)
```

## 11. Deliverables

- Classifier: `C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\classify_254_reg_sites.py`
- Raw JSON: same scratchpad, `classify_254_reg_sites.json`
- Target-probe helper: same scratchpad, `probe_targets.py`
- Reconciliation script (locates the deferred 254th site): same scratchpad, `g011_diff.py`
- Reconciliation JSON: same scratchpad, `g011_diff.json`
- Deferred-site probe (±128 B window, target bytes, .pdata test): same scratchpad, `g011_probe_missing.py`
- This document: `C:\Users\user\Downloads\eac\DRIVER_254_REG_SITES_CLASSIFIED.md`
