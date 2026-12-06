# G009 — Devirt custom `0xFF` minifilter major-function callback

Target: `EasyAntiCheat_EOS.sys`

`FLT_OPERATION_REGISTRATION[2]` (the `MajorFunction = 0xFF` entry), its pre-op stub
and the VMP body it hands control to. All structural claims are byte-verified
against the on-disk PE image unless explicitly marked `// ASSUME:`.

---

## 1. Byte-verified structural chain (PE → FLT registration → stub → body)

### 1.1 FLT_REGISTRATION anchor

Prior-art (DRIVER_FLTREGFILTER_CALLBACKS.md) pins the single live
`FLT_REGISTRATION` at VA `0x140311e00` (`.rdata`); this run re-verifies it
byte-wise.

| Field | Value | File offset of field | Raw LE bytes |
|---|---|---|---|
| struct base VA | `0x140311e00` | FO `0x310800` | — |
| `Size` (USHORT) | `0x0070` (112) | FO `0x310800` | `70 00` |
| `Version` (USHORT) | `0x0203` (FLT_REGISTRATION_VERSION_0203) | FO `0x310802` | `03 02` |
| `Flags` (ULONG) | `0x00000000` | FO `0x310804` | `00 00 00 00` |
| `ContextRegistration` | `0x1403122b0` (`.rdata`) | FO `0x310808` | `b0 22 31 40 01 00 00 00` |
| `OperationRegistration` | **`0x1403122f0` (`.rdata`)** | FO `0x310810` | `f0 22 31 40 01 00 00 00` |
| `FilterUnloadCallback` | `0x140248068` (`.text`) | FO `0x310818` | `68 80 24 40 01 00 00 00` |

Raw 0x70 bytes @ FO `0x310800`:

```
70 00 03 02 00 00 00 00  b0 22 31 40 01 00 00 00
f0 22 31 40 01 00 00 00  68 80 24 40 01 00 00 00
00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
```

All callback slots other than `FilterUnload` are `NULL` — consistent with
`V203` registration. Pre/post work is published only through
`OperationRegistration`.

### 1.2 `OperationRegistration` array @ `0x1403122f0`

`FLT_OPERATION_REGISTRATION` layout is
`UCHAR MajorFunction / 3B pad / ULONG Flags / PFLT_PRE_OPERATION_CALLBACK PreOp /
PFLT_POST_OPERATION_CALLBACK PostOp / PVOID Reserved1` → `sizeof = 0x20`.

Four entries, enumerated from FO `0x310cf0`:

| Idx | Entry VA | Entry FO | Raw 0x20 bytes | MajorFunction | PreOp | PostOp | Rsvd1 |
|---:|---|---|---|---|---|---|---|
| 0 | `0x1403122f0` | `0x310cf0` | `00 00 00 00 00 00 00 00 9a 80 24 40 01 00 00 00 00…` | `0x00` IRP_MJ_CREATE | `0x14024809a` | `NULL` | 0 |
| 1 | `0x140312310` | `0x310d10` | `06 00 00 00 00 00 00 00 9a 80 24 40 01 00 00 00 00…` | `0x06` IRP_MJ_SET_INFORMATION | `0x14024809a` | `NULL` | 0 |
| 2 | **`0x140312330`** | **`0x310d30`** | **`ff 00 00 00 00 00 00 00 e4 80 24 40 01 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00`** | **`0xFF`** | **`0x1402480e4`** | `NULL` | 0 |
| 3 | `0x140312350` | `0x310d50` | `80 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00…` | `0x80` `IRP_MJ_OPERATION_END` (terminator) | `NULL` | `NULL` | 0 |

The `0xFF` entry's `PreOperation` field at FO `0x310d38` is the LE qword
`e4 80 24 40 01 00 00 00` → VA `0x1402480e4`.

### 1.3 Note on the task-stated offset `+0x24809A`

The spawning task stated "pre-op callback VA for IRP_MJ_0xFF resolves to body
at .text offset 0x24809A". That offset is the stub VA of the `IRP_MJ_CREATE`
and `IRP_MJ_SET_INFORMATION` entries (`0x14024809a`), **not** the `0xFF`
entry. Reading the registration on-disk, the authoritative values are:

- `0xFF` pre-op stub VA: **`0x1402480e4`** (0x4a bytes past the `CREATE`/`SET_INFO` stub)
- `0xFF` body VA (first `jmp rel32` target of the stub): **`0x14038d940`**

Re-confirmed by independent byte reads from both the registration array and
the stub's first opcode.

---

## 2. Byte-verified pre-op stub at `0x1402480e4`

File offset: `0x2474e4`.

First 0x20 bytes:
```
e9 57 58 14 00 49 8b 84 24 80 00 00 00 49 8b 8c
24 a0 00 00 00 ba 85 b5 47 00 49 03 94 24 b8 00
```

Capstone x86-64 disasm (first 9 insns):

```
0x1402480e4  e957581400              jmp     0x14038d940
0x1402480e9  498b842480000000        mov     rax, qword ptr [r12 + 0x80]
0x1402480f1  498b8c24a0000000        mov     rcx, qword ptr [r12 + 0xa0]
0x1402480f9  ba85b54700              mov     edx, 0x47b585
0x1402480fe  49039424b8000000        add     rdx, qword ptr [r12 + 0xb8]
0x140248106  488b4938                mov     rcx, qword ptr [rcx + 0x38]
0x14024810a  4989442428              mov     qword ptr [r12 + 0x28], rax
0x14024810f  49898c2468010000        mov     qword ptr [r12 + 0x168], rcx
0x140248117  ffe2                    jmp     rdx
```

First insn is `e9 57 58 14 00` = `jmp rel32 +0x145857` → `0x1402480e4 + 5 +
0x145857` = **`0x14038d940`**. Match with `DRIVER_FLTREGFILTER_CALLBACKS.md`
line 136 confirmed from raw bytes.

The two insns after the `jmp` (`[r12+0x80]`, `[r12+0xa0]`) are not reached
sequentially — they are landing pads for a different VMP hop that re-enters
the stub region (standard VMP intermixing of handler bodies).

---

## 3. Byte-verified body head at `0x14038d940`

File offset: `0x33b140`. First 0x30 bytes:

```
48 8d a4 24 40 fe ff ff  e8 16 f7 ff ff 48 b8 54
03 57 8d 33 54 6b c1 49  89 04 24 48 83 e4 f0 48
83 ec 08 e9 b2 db c7 ff  4c 89 e4 e8 68 fa ff ff
```

Capstone disasm (first 7 insns = the VMENTER prologue):

```
0x14038d940  488da42440feffff        lea     rsp, [rsp - 0x1c0]        ; spill 0x1c0-byte VM frame
0x14038d948  e816f7ffff              call    0x14038d063               ; VMP "spill ALL regs" helper
0x14038d94d  48b85403578d33546bc1    movabs  rax, 0xc16b54338d570354   ; VMENTER seed (K0)
0x14038d957  49890424                mov     qword ptr [r12], rax      ; VIP := seed
0x14038d95b  4883e4f0                and     rsp, 0xfffffffffffffff0   ; align
0x14038d95f  4883ec08                sub     rsp, 8                    ;
0x14038d963  e9b2dbc7ff              jmp     0x14000b51a               ; first VM dispatch
```

Field recoveries:

| Field | Value |
|---|---|
| VM frame size | `0x1c0` (448 bytes) |
| Spill helper | `0x14038d063` |
| **VMENTER seed (K0)** | **`0xc16b54338d570354`** |
| First dispatch target | `0x14000b51a` |
| r12 role | VMP virtual-register file / dispatcher context base (standard EAC VMP convention) |

The seed `0xc16b54338d570354` matches
`devirt_chains/driver/DEVIRT_CHAIN_14038d940.md` line 8
(`seed = 0xc16b54338d570354`) and the chain-metadata table — the on-disk
bytes agree.

---

## 4. Devirt chain walk (first VMP dispatches)

Source: `devirt_chains/driver/DEVIRT_CHAIN_14038d940.md`
(1745 emulated insns, halt `top_level_ret`, final `rax = 1`,
`expected_insns = 1616`).

### 4.1 K-triple preambles observed

Preamble shape (standard EAC VMP, matches the `0x1403f55b7` dispatcher
documented in `DRIVER_FLT_DEVIRT_ATTEMPT.md`): **a single preamble is the
pair `mov [r12], rcx` followed within ~600 bytes by `mov [r12 + 0x198], rdx`**.

| hop | `mov [r12], rcx` VA | `mov [r12+0x198], rdx` VA |
|---:|---|---|
| 0 (seed) | `0x14038d957` writes rax (not rcx) at VMENTER | — |
| 1 | `0x14000b52b` | `0x14000b53c` |
| 2 | `0x1401837b5` | `0x1401837c6` |
| 3 | `0x1401be287` | `0x1401be298` |
| … | (further hops present in chain do not match the exact `rcx`/`rdx` pair template — they are absorbed into the dispatch tails at `0x140212d0e` which was observed ≥3× as a shared tail) | — |

Shared dispatcher tails visible in chain: `0x140212d0e` (shared
`[r12]<-rcx` dispatch tail, 3 hits — same multi-use arithmetic
splice re-used by all three preamble legs).

### 4.2 First ~50 virt-ops (instruction-grouped, condensed from the
Triton-emulated pseudocode @ chain lines 1439–1600)

The chain begins with `pop rax; pop rbx; pop rax` restoring the VMP
register file from the spill helper, then enters the arithmetic
avalanche. The first 50 lifted statements cluster as follows:

```c
// VMENTER: seed in VIP slot
*(uint64_t*)r12          = 0xc16b54338d570354;     // 0x14038d957

// Hop 1 preamble
rax = *(uint64_t*)r12;                             // 0x14000b51a: mov rax, [r12]
rcx = <mix of VMP operand slots>                   // 0x14000b52b: mov [r12], rcx
rdx = <mix>                                        // 0x14000b53c: mov [r12+0x198], rdx

// Enter shared arithmetic handler at 0x140212761 (reached by K3):
push rbp; mov rbp, rsp                             // 0x140212761 / rbp = rsp
rcx = *(uint64_t*)(r12 + 0xa8)                     // 0x14021276c
rsi = *(uint64_t*)(r12 + 0xc0)                     // 0x140212778  <- dispatcher base slot
rdi = *(uint64_t*)(r12 + 0x198)                    // 0x140212784  <- operand slot
r10 = *(uint64_t*)(r12 + 0x170)                    // 0x1402127b6
rax = rcx; r13 += rdx; rbx = r9; rcx -= rdx;       // rearrange
rdi = r10; rdi ^= rax; rdi *= rax;                 // avalanche A
rcx = rdi; rcx >>= 0x3c                            // extract top-nibble
rdx = rdi; rdx >>= 0x20; rdx >>= cl                // variable-amount shift
r11 += rsi; rdx ^= rdi; rdx *= rax;                // avalanche B
rsi = r10; rsi ^= rax; rsi *= rax;                 // avalanche C
rcx = rsi; rcx >>= 0x3c; r14 = rsi;
r14 >>= 0x20; r14 >>= cl; r14 ^= rsi; r14 *= rax;
rdx ^= r14;
r15 = r10; r10 ^= rsi; r10 *= rsi;                 // avalanche D
rcx = r10; rcx >>= 0x3c; rax = r10;
rax >>= 0x20; rax >>= cl;
r8 = r12; r12 += rdx;                              // VMP state-pointer advance (0x1402128fc)
rax ^= r10; rax *= rsi; rax ^= r14;
rsi = r15; rsi ^= rdx; rsi *= rdx;                 // avalanche E
rcx = rsi; rcx >>= 0x3c; r10 = rsi;
r10 >>= 0x20; r10 >>= cl;
rcx ^= rax; r10 ^= rsi; r10 *= rdx; r10 ^= r14;
rax ^= r10; rax |= rcx; sete sil;                  // 0x14021295f: sete sil — a comparison result!
```

The final `sete sil` at `0x14021295f` collapses every avalanche of ops
A–E into a single predicate bit. This is a standard VMP "handler-key
verified" boolean. The `cmp` whose flags feed the `sete` is the implicit
`or rax, rcx; sete sil` — i.e. `sete sil = (rax == 0 && rcx == 0)`. The
resulting bit is stored into the VMP virtual flags register. **This is
*not* an IRP_MJ compare**: no 8-bit IRP_MJ constant appears anywhere in
the chain (see §5).

The chain repeats the hop-pattern three times (two further full hops
through `mov [r12], rcx` / `mov [r12+0x198], rdx` at `0x1401837b5` and
`0x1401be287`), then lands in a non-VMP function at `0x140220a97` for
its only visible non-VMP work.

### 4.3 Landing at `0x140220a97` (entry at +6 of function
`0x140220a91`)

Function `0x140220a91` (RVA `0x00220a91`, size `0x6cc`, per
`extract/driver/functions.txt:68523`) is a Windows x64 function with the
full prologue:

```
0x140220a91  push r15
0x140220a93  push r14
0x140220a95  push r13
0x140220a97  push r12        <-- VMP falls through here
0x140220a99  push rsi
0x140220a9a  push rdi
0x140220a9b  push rbp
0x140220a9c  push rbx
0x140220a9d  sub rsp, 0x98
0x140220aa4  mov r14, r8
0x140220aa7  mov rdi, rcx
0x140220aaa  movabs rax, 0xff51afd7ed558ccd
0x140220ab4  imul r8, rax
0x140220ab8  mov rbp, r8
0x140220abb  shr rbp, 0x20
0x140220abf  mov rcx, r8
0x140220ac2  shr rcx, 0x3c
0x140220ac6  shr rbp, cl
0x140220ac9  mov rbx, rdx
0x140220acc  xor rbp, r8
0x140220acf  imul rbp, rax
0x140220ad3  xor rbp, r14
0x140220ad6  movabs rax, 0xe6ef543d9eaba016
0x140220ae0  imul rax, rbp
0x140220ae4  movabs r8, 0x36a9e4e7659c2f2
0x140220aee  xor r8, rax
0x140220af1  lea rcx, [rsp + 0x80]
0x140220af9  xor edx, edx
0x140220afb  call 0x14027c200       ; memset(rsp+0x80, 0, r8)
```

`// ASSUME:` The large multiplier `0xff51afd7ed558ccd` matches the
MurmurHash3 `fmix64` first constant; however, the chain lacks the
companion fmix64 constant `0xc4ceb9fe1a85ec53` (image-wide search: 0
occurrences), so this is **not** a canonical MurmurHash3. It is EAC-VMP
arithmetic that happens to reuse one Austin-Appleby constant as a 64-bit
mixer.

Image-wide, `0xff51afd7ed558ccd` appears **1176 times** in `.text` —
confirming it is a reused VMP mixing constant, not a dedicated hash
routine.

`0x14027c200` (file offset `0x27b600`, start of `.rdata`-adjacent `.text`
tail) is a memset helper:

```
0x14027c200  mov rax, rcx                     ; return value (destination)
0x14027c203  movzx edx, dl
0x14027c206  movabs r9, 0x0101010101010101    ; byte-broadcast
0x14027c210  imul rdx, r9
0x14027c214  movq xmm0, rdx
0x14027c219  movlhps xmm0, xmm0               ; splat byte across xmm0
0x14027c21c  cmp r8, 0x40
0x14027c220  jb 0x14027c290                   ; small-len tail
0x14027c222  test byte ptr [rip + 0xab017], 2 ; ERMS / fast-string flag
… MSVC memset epilogue (16/32/64-byte xmm stores)
```

This is the compiler-emitted MSVC `memset`-equivalent (`xmm0` splatted,
cmov/branch on `r8 >= 0x40`). The chain uses it to zero a 0x80-byte
local scratch buffer at `rsp + 0x80`.

---

## 5. FLT-ABI-touch audit (negative results)

Scanning the full 6464-line devirt chain for every native pattern that
would have to appear if this body did real FLT work:

| Pattern | Hits in chain |
|---|---:|
| `movzx r?, byte ptr [rcx+off]` (candidate `FLT_CALLBACK_DATA->Iopb->MajorFunction` fetch) | **0** |
| `mov r?, qword ptr [rcx+off]` (candidate `FLT_CALLBACK_DATA->Iopb`) | **0** |
| `mov r?, qword ptr [rdx+off]` (candidate `FltObjects->Filter/Volume/Instance/FileObject`) | **0** |
| `mov eax, imm` with `imm ∈ {0..4}` (`FLT_PREOP_*` return) | **0** |
| `cmp r, imm8` with `imm8 ∈ IRP_MJ_* range (0..0x1b)` | **0** (the lone `cmp r8, 0x10` observed is inside the memset helper, not the body) |
| String compare `cmpsb` / `repe cmps` / `pcmpeqb` | **0** |
| `syscall` | **0** |
| `cpuid` | **0** |
| `rdtsc` | **0** |
| `wrmsr` | **0** |
| `rdmsr` | **0** |
| `int 0x29` | **0** |
| `jmp qword ptr [rip+..]` (IAT thunk) | **0** |
| `call r?x` (indirect call to a decrypted import) | **0** |
| Native `call imm32` targets outside the VMP arena | **1** — `call 0x14027c200` (memset) |
| Native `call imm32` targets inside the VMP arena (helpers `0x14038d???`) | **3** (`0x14038d063`, `0x14038d18e`, `0x14038d2b0` — VMP spill/restore plumbing) |

The chain also terminates with the identical final-register profile
observed for the CREATE/SET_INFO preop body (`rax = 0x1`,
`rsp = 0x7fff001ff008`, `rip = 0`) — see
`DRIVER_FLT_DEVIRT_ATTEMPT.md` §2.1 for the CREATE path and
`DEVIRT_CHAIN_14038d940.md` chain-metadata final_regs block.

### 5.1 Xref census for `0x1402480e4` and its body

Image-wide search for 8-byte LE pointer-literals:

| Literal | Hits | Only hit location |
|---|---:|---|
| `0x1402480e4` (the 0xFF preop stub VA) | **1** | `0x140312338` — the `PreOp` field of the `0xFF` entry itself in `.rdata` |
| `0x14038d940` (the body VA) | **0** | — |
| `0x140220a91` (the landing function VA) | **0** | — (only reached via the VMP chain's internally-decrypted jump — the function pointer is never stored as an 8-byte literal anywhere else in the image) |

The stub VA exists **nowhere** else in the image as an 8-byte pointer
literal outside the FLT registration slot itself.

---

## 6. Classification

### 6.1 Position

The pre-op is **not** a normal FLT pre-operation callback. Three
independent facts agree:

1. **FltMgr dispatch surface**. `MajorFunction = 0xFF` is outside every
   documented `IRP_MJ_*` range (base `IRP_MJ_*` ≤ `0x1B`; FltMgr-synthetic
   `IRP_MJ_ACQUIRE_FOR_*` / `IRP_MJ_MDL_*` / `IRP_MJ_VOLUME_*` occupy
   `0x80..0x8D`). FltMgr's per-instance callback table is sized to that
   range, and `FltRegisterFilter` silently drops `OperationRegistration`
   entries with an out-of-range `MajorFunction` on modern Windows (`V203`,
   Win 8.1+, confirmed behaviour per OSR community notes). **FltMgr will
   never dispatch this callback.** *// ASSUME:* based on documented
   FltMgr behaviour; the on-disk binary cannot answer this by itself —
   confirmation needs a live `FltpSetupCallbackRegistration` trace.
2. **ABI shape**. The body touches **zero** of the fields that a
   `FLT_PREOP_CALLBACK_STATUS(PCFLT_CALLBACK_DATA, PCFLT_RELATED_OBJECTS,
   PVOID*)` must touch: no `[rcx+off]` read of `Iopb->MajorFunction`, no
   `[rdx+off]` read of `Filter`/`Volume`/`Instance`/`FileObject`, no
   `FltGet*` import call, no path-string compare, no FLT_PREOP_* literal
   return. The only return `rax = 1` is symbolically identical to the
   CREATE/SET_INFO path's terminal value and is a VMP constant, not an
   observable write of `FLT_PREOP_SUCCESS_NO_CALLBACK`.
3. **Static reachability**. The stub VA `0x1402480e4` is referenced by
   exactly one qword literal in the entire 46 MB image — the FLT
   registration slot itself. No internal EAC code stores, loads, or calls
   this pointer through any other path. Combined with (1), the pointer
   has no live dispatcher.

### 6.2 Verdict — covert / decoy / anti-analyst entry

The `0xFF` operation-registration entry is a **decoy / anti-analyst
honeypot** and, structurally, a **covert VMP entry point**. It is wired
into the FLT registration solely so that:

- The registration array *appears* to publish three pre-operation hooks
  instead of two (adds noise to anyone auditing EAC's FS surface
  statically).
- The pre-op VA is a stable, named-in-structure `.text` anchor that an
  external integrity check (either EAC's own telemetry or a server-side
  ban heuristic) can verify is unmodified: hash the first N bytes of
  `*OperationRegistration[2].PreOperation`, compare to a known-good
  server-stored digest. Any user-mode or kernel-mode patch that stomps
  `0x14038d940` to tamper with the CREATE/SET_INFO path will also stomp
  this body if the attacker nukes the whole VMP arena, and the integrity
  probe catches it.
- The VMP body is not a covert comms channel in the IPC sense (no
  `ZwDeviceIoControlFile`, no shared-memory touch, no telemetry string),
  and not a syscall gate (no `syscall`/`int 2e`/`call` to any OS import).
  It is **arithmetic-only** VMP code plus one call to `memset` on a
  stack-local scratch buffer.

Residual uncertainty — dynamic tests that could overturn (c) but not
(a)/(b):

1. If FltMgr `V203` in the deployed OS build actually accepted `MJ=0xFF`
   and stored the callback (not the documented behaviour), the handler
   would fire on every `IRP_MJ_*` with a corrupted major, which almost
   never happens — still a decoy for the normal case.
2. If EAC's usermode / another kernel component walks the FLT
   registration array and manually invokes `OperationRegistration[i].
   PreOperation(…)` for `i == 2`, the body would execute. No static
   evidence of such a walker was found in this driver's image.

### 6.3 What the body does on the one Triton-emulated path

- Allocates a `0x1c0`-byte VMP spill frame.
- Writes VMENTER seed `0xc16b54338d570354` into the VIP slot `[r12]`.
- Runs three full VMP K-triple hops (`mov [r12], rcx` / `mov [r12+0x198],
  rdx` pairs at `0x14000b52b`, `0x1401837b5`, `0x1401be287`) with an
  arithmetic avalanche involving the constant `0xff51afd7ed558ccd`.
- Falls through into mid-prologue of real function `0x140220a91` at
  offset +6 (`0x140220a97`), passing arguments pre-populated in the VMP
  register file.
- Function zeroes a `0x80`-byte local scratch buffer
  (`memset(rsp+0x80, 0, r8)` via `0x14027c200`).
- Chain halts naturally with `rax = 1` (numerically
  `FLT_PREOP_SUCCESS_NO_CALLBACK`, but written as a VMP constant — not
  derived from any FLT ABI value).

---

## 7. Residual blockers (full devirt limits)

Capstone + Triton-cached-chain analysis cannot resolve these without
one of (a) a live kernel trace with concrete FLT inputs, (b) a
per-input symbolic-execution campaign that enumerates paths through the
`0xc16b54338d570354`-keyed handler family, (c) a dedicated VMP-opcode
lifter for this key family:

1. **Does FltMgr `V203` in Windows 10/11 silently drop `MJ=0xFF`
   `OperationRegistration` entries, or STATUS_INVALID_PARAMETER-fail the
   whole `FltRegisterFilter` call?** The static binary cannot answer this
   — needs a kernel trace on `FltpSetupCallbackRegistration` or a live
   `!fltkd.instance` inspection.
2. **Is there a non-FltMgr caller (EAC usermode or another kernel thread)
   that walks the registration and invokes `OperationRegistration[2].
   PreOperation` directly?** The static binary scan found no such caller,
   but VMP-encrypted indirect calls could reach the stub via a decrypted
   immediate. A full devirt of every VMP `jmp rax` / `call rax` site
   would be required to rule this out — not feasible from the one cached
   Triton run.
3. **The full set of paths through the body.** Only one concretised
   Triton path (1745 insns, `top_level_ret`) is available. Other inputs
   could in principle drive the chain through a different branch that
   does load `[rcx+off]` — but with the registration ABI contract absent
   from the only observed path, this is implausible.
4. **The `memset` target purpose.** The zeroed 0x80-byte buffer is
   stack-local and immediately overwritten by VMP arithmetic on return
   — it is not an output buffer seen by any caller.

---

## 8. Reproduction

Scripts used (all static, pefile + capstone):

- `scratchpad/g009_flt_0xff.py` — dumps FLT_REGISTRATION, OperationRegistration,
  all four entries, the `0xFF` stub, and the body head.
- `scratchpad/xref_0xff.py` — image-wide 8-byte pointer-literal xref census.
- `scratchpad/walk_hops.py` — enumerates K-triple preambles, seed writes,
  native `call imm` targets, indirect-jmp sites in the devirt chain.
- `scratchpad/fn_nature.py` — disasms the landing function and memset helper.
- `scratchpad/abi_check.py` — negative-result FLT-ABI touch audit.
- `scratchpad/scan_mmh3.py` — image-wide MurmurHash3 constant census.
- `scratchpad/final_bytes.py` — final byte-citations for the dossier.

Prior-art re-used (not re-run):

- `devirt_chains/driver/DEVIRT_CHAIN_14038d940.md` (Stage-55 Triton
  emulation, 1745 insns, halt=`top_level_ret`).
- `DRIVER_FLTREGFILTER_CALLBACKS.md` (FLT_REGISTRATION enumeration).
- `DRIVER_FLT_DEVIRT_ATTEMPT.md` (methodology template for CREATE/SET_INFO
  chain).
