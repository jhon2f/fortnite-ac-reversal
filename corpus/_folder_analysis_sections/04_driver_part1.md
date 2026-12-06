# Section 04: Driver (EasyAntiCheat_EOS.sys) — Part 1

## Binary fingerprint

| Property | Value |
|---|---|
| Path | `EasyAntiCheat_EOS.sys` |
| Machine | `0x8664` (AMD64) |
| ImageBase | `0x140000000` |
| SizeOfImage | `0x2c57000` (~46 MB) |
| AddressOfEntryPoint → DriverEntry | `0x14027c438` |
| Total pdata fns | **5,602** |
| Static IAT imports | **1** — `FLTMGR.SYS!FltRegisterFilter` |
| FltRegisterFilter IAT thunk | `0x14031de78` |
| Compiler-emitted jmp stub (`ff 25`) | `0x14027c400` |
| `.text` native code | `0x140001000` .. `0x14027c464` |
| Secondary small exec section | `0x140385000` .. `0x14038cc00` |
| VMP blob | `0x14038d000` .. `0x140c46000` (4,093 pdata fns live inside) |
| Native (non-VMP) pdata fns | 1,509 |
| fmix64 API wrappers | 1,087 (identified by inline M1 `0xff51afd7ed558ccd`) |
| Inline fmix64 M1 constant sites | 1,088 |
| Master dispatch table slots (Stage 43) | 1,902 unique `.rdata` QWORDs |

Every kernel API besides `FltRegisterFilter` is dispatched through a distributed MurmurHash3-`fmix64` name-hash resolver with per-wrapper arithmetic. VMP's CFG-flattened indirect dispatch hides roughly 5,601 fns from static direct-call reachability.

## DriverEntry chain + trace

```
PE EP = 0x14027c438
  ├── call 0x14027c408   (__security_init_cookie)
  └── call 0x14017d881   (real_DriverEntry wrapper, ONE instruction long)
          └── jmp 0x14046e812   (VMP ENTRY STUB — real DriverEntry)
                  ├── lea rsp, [rsp - 0x1c0]        ; 448-B VM context frame
                  ├── call 0x14038d063              ; PRIMARY DISPATCHER (serves 9,191 handlers)
                  ├── movabs rax, 0x43dfaad29144ae98 ; initial VIP seed → [r12]
                  ├── and rsp, 0xfffffffffffffff0
                  ├── sub rsp, 8
                  └── jmp 0x142517718                ; → first VM handler
```

**Byte-verified first VM handler (`0x142517718`)**:

```asm
0x142517718  mov    rax, [r12]                       ; VIP = 0x43dfaad29144ae98
0x14251771c  movabs rcx, 0xb8cc4990e47bfa20          ; K1
0x142517726  add    rcx, rax                          ; new VIP
0x142517729  mov    [r12], rcx
0x14251772d  movabs rdx, 0x3338d6ad0c57f64f          ; K2
0x142517737  add    rdx, rax
0x14251773a  mov    [r12+0x198], rdx                 ; primary operand slot
0x142517742  add    rcx, [r12+0xc0]                  ; + dispatcher base
0x14251774a  movabs rax, 0x3540b9c8a831f5d           ; K3 opcode id
0x142517754  add    rax, rcx
0x142517757  jmp    rax                               ; → next handler
```

Formula (byte-verified by unicorn): `next = K3 + K1 + VIP + 0x140003dc3 = 0x1404405d8`.

**Shared VMP helpers** (counted across cluster #2 chains):

| Helper VA | Role | Calls |
|---|---|---:|
| `0x14038d063` | Context-save prologue (saves GPRs+XMMs into stack frame) | 41 |
| `0x14038d18e` | Context-restore prologue (mirror of 0x14038d063) | 17 |
| `0x14038d3d8` | VMEXIT routine (restores all 16 XMMs + 16 GPRs) | 6 |
| `0x14038d2b0` | Secondary restore | 4 |
| `0x1403902ad` | Rare path | 1 |

**Dynamic trace** (unicorn, 500,000 instructions, 269 handler transitions, 18 unique handlers visited). Static reachability is near-zero (see §Reachability). Full trace files:

| Depth | Step → Handler | Visits |
|---:|---|---:|
| 1 | `0x1404405d8` (VMEXIT+NATIVE_CALL gateway) | 1 |
| 2 | `0x1403ca54b` (MEMORY_SCAN, 108 ext reads) | 1 |
| 3 | `0x14049adb2` | 1 |
| 4 | `0x140493bf5` | 1 |
| 5 | `0x14038efb6` (CTX_FULL_UPDATE) | 2 |
| 6 | `0x14049f96a` (CTX_REWRITE) | 2 |
| 7 | `0x14043afc9` | 2 |
| 8 | `0x1403c3632` | 1 |
| 9–12 | `0x140466247` (LOOP_BODY, 4-iter) | 4 |
| 13 | `0x1404486ed` | 1 |
| 15 | `0x14041c88e` | 1 |
| 18 | `0x140392047` | 1 |
| 19 | `0x1403a41b6` (1,751 ext reads / 1,218 writes) | 1 |
| 20–29 | `0x1403e3289` (LOOP_BODY_LARGE, 10-iter) | 14 |
| 34–59 | `0x1403b8ba5` | 26 |
| 60–89 | `0x14043164d` | 30 |
| 90 | `0x14040fecd` | 1 |
| 91–510 | `0x1403c595c` (final hot loop) | 420 |

## Entry handler set + per-handler verification

19 unique VM handlers total visited across DriverEntry's VM program (1,000,000 insns emulated, 510 transitions). Per-handler semantic labels (byte-verified via unicorn slot-read/write tracking against VM context `r12`):

| Handler VA | First step | Visits | Semantic class |
|---|---:|---:|---|
| `0x142517718` | 1 | 1 | STEP_0_TEMPLATE (writes primary operand K2+VIP → [r12+0x198]) |
| `0x1404405d8` | 12 | 1 | STEP_1_VMEXIT_GATEWAY (reads 53 slots, VMEXIT + native call, re-enters with new VIP) |
| `0x1403ca54b` | 912 | 1 | MEMORY_SCAN (108 ext reads) |
| `0x14049adb2` | 1940 | 1 | ARITH_WITH_MEM (49/59 ext) |
| `0x140493bf5` | 2047 | 1 | COMPLEX_CTX_UPDATE (writes 6 slots) |
| `0x14038efb6` | 3002 | 2 | CTX_FULL_UPDATE (reads all 53 slots, writes 47+) |
| `0x14049f96a` | 3279 | 2 | CTX_REWRITE (rewrites nearly entire context) |
| `0x14043afc9` | 3434 | 2 | MULTI_OPERAND_ARITH (48/58 ext) |
| `0x1403c3632` | 3544 | 1 | ARITH |
| `0x140466247` | 7760 | 4 | LOOP_BODY (4-iter inner) |
| `0x1404486ed` | 17819 | 1 | ARITH |
| `0x14041c88e` | 18196 | 1 | ARITH |
| `0x140392047` | 18494 | 1 | ARITH |
| `0x1403a41b6` | 20551 | 1 | ARITH (1,751/1,218 ext) |
| `0x1403e3289` | 35945+ | 14 | LOOP_BODY_LARGE (10-iter) |
| `0x1403b8ba5` | 51261+ | 26 | repeating slot-arith |
| `0x14043164d` | 81759+ | 30 | hot ctx updater (113/90 ext per visit × 30) |
| `0x14040fecd` | 127089 | 1 | ARITH |
| `0x1403c595c` | 129056+ | **420** | terminal hot loop (reads 20 slots, 122/86 ext per visit) |

VM context layout highlights:
- `[r12]` = VIP
- `[r12+0x198]` = primary operand slot
- `[r12+0xc0]` = dispatcher base (`0x140003dc3` baked in at DriverEntry start)
- `[r12+0x190]`, `[r12+0x1a0]`, `[r12+0x1a8]`, `[r12+0x1b0]` = secondary operand slots
- Native stack frame reserved by VMENTER = 0x1c0 B (448 B = 56 QWORDs; covers 16 GPRs + 16 XMM save area)

## FltRegisterFilter callbacks (the lone IAT import)

No direct static `call [IAT]` or `call rel32` to the `FltRegisterFilter` thunk exists. The only reference is the compiler-emitted `jmp [0x14031de78]` stub at `0x14027c400`. The actual `call FltRegisterFilter` is assembled inside a VM handler from a decrypted `movabs rax, imm64 ; call rax`. The FLT_REGISTRATION struct therefore had to be located by signature-shape scan over `.rdata`/`.data`.

**Candidates** (2 passed):

### `0x1402ceaa8` — stub registration (empty)

Size `0x40`, Version `0x0202` (Win8), every slot NULL. No OperationRegistration array.

### `0x140311e00` — real registration

| Field | Value |
|---|---|
| Size | `0x70` (112) |
| Version | `0x0203` (Win 8.1+, current SDK) |
| Flags | 0 |
| ContextRegistration | `0x1403122b0` (.rdata) |
| OperationRegistration | `0x1403122f0` (.rdata) |
| FilterUnloadCallback | `0x140248068` (.text) |
| InstanceSetupCallback | NULL |
| InstanceQueryTeardownCallback | NULL |
| InstanceTeardownStartCallback | NULL |
| InstanceTeardownCompleteCallback | NULL |
| GenerateFileNameCallback | NULL |
| NormalizeNameComponentCallback | NULL |
| NormalizeContextCleanupCallback | NULL |
| TransactionNotificationCallback | NULL |
| NormalizeNameComponentExCallback | NULL |
| SectionNotificationCallback | NULL |

**FilterUnloadCallback** @ `0x140248068`:

```asm
jmp 0x1404995f6
mov rax, qword ptr [r12 + 0xb8]
mov qword ptr [r12], 3
lea rcx, [rax + 0x42e768]
```

**OperationRegistration @ `0x1403122f0`** (4 entries incl. terminator):

| # | MajorFunction | PreOp VA | PostOp | Semantic |
|---:|---|---|---|---|
| 0 | `0x00` IRP_MJ_CREATE | `0x14024809a` → `0x1403f55b7` | NULL | File open/create — core access mediation |
| 1 | `0x06` IRP_MJ_SET_INFORMATION | `0x14024809a` → `0x1403f55b7` | NULL | Set file metadata (rename, delete, size) |
| 2 | `0xff` sentinel | `0x1402480e4` → `0x14038d940` | NULL | — |
| 3 | `0x80` sentinel | NULL | NULL | — |

Unique IRP major codes filtered: **2** (`IRP_MJ_CREATE`, `IRP_MJ_SET_INFORMATION`).

**Pre-op for IRP_MJ_CREATE / IRP_MJ_SET_INFORMATION** @ `0x14024809a`:

```asm
jmp 0x1403f55b7
mov rax, qword ptr [r12]
movabs rcx, 0x3d3d0f6b58975be   ; VMENTER key (cluster #2 dispatcher 21)
add rcx, rax
mov qword ptr [r12], rcx
```

**Filter altitude** is NOT stored in the FLT_REGISTRATION; it lives in the registry at `HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Instances\<instance>\Altitude`. No altitude string is embedded in the binary. (Historically EAC uses the `FSFilter Anti-Virus` group, range 320000–329998.)

## FLT preop dispatcher + deny-path probe + devirt attempt

**Target `0x1403f55b7` — unified VMENTER servicing both `IRP_MJ_CREATE` (0x00) and `IRP_MJ_SET_INFORMATION` (0x06).**

Dispatcher head:

```asm
0x1403f55b7  lea    rsp, [rsp - 0x1c0]
0x1403f55bf  call   0x14038d063              ; shared context-save prologue
0x1403f55c4  movabs rax, 0x374acc68cabbc9c5  ; VMENTER selector key
0x1403f55ce  mov    qword ptr [r12], rax
0x1403f55d2  and    rsp, 0xfffffffffffffff0
0x1403f55d6  sub    rsp, 8
0x1403f55da  jmp    0x1412724ad              ; → first VM handler
```

382 native insns in the first 0x800 B; 0 conditional branches, 83 unconditional jumps, 51 direct calls, **0 touches of rcx (Data) or rdx (FltObjects)** — pure VMENTER. Every `MajorFunction` compare, every `FltObjects` field read, and every `FLT_PREOP_*` return is encoded inside VMP bytecode.

**K-triple chain walk (dispatcher base `0x140003dc3`)** — 4 hops observed, all forwarding/decrypt handlers, no real op reached on a single symbolic path:

| hop | preamble VA | K1 | K2 | K3 | handler VA |
|---:|---|---|---|---|---|
| 1 | `0x1412724be` | `0xb95312a1723dd695` | `0xc698ecfeb989bfae` | `0xf6220f5c34cecf4` | `0x1424adfaa` |
| 2 | `0x141d27869` | `0x6d3fd33a392400e1` | `0x190030a4441c0ac2` | `0xf6220f5c34cecf4` | `0x1424adfaa` |
| 3 | `0x141998844` | `0x823d161c1034b2a3` | `0xdf07b85becd5c18a` | `0xf6220f5c34cecf4` | `0x1424adfaa` |
| 4 | `0x14013396f` | `0xef438d6f18ff424b` | `0xcd9bf890f424203e` | `0xf6220f5c34cecf4` | `0x1424adfaa` |

**DENY-path probe (Stage 85)** — opaque VM hashes recovered from symbolic devirt:

| cmp VA | insn | opaque 64-bit immediate |
|---|---|---|
| `0x1424adff0` | `cmp r14, rax` | `0x35467284573dc008` |
| `0x1424ae003` | `cmp r14, rdx` | `0x9e17b4914f047b20` |
| `0x1424ae013` | `cmp r14, rdx` | `0x9e17b4914f047b1f` |
| `0x1424ae540` | `cmp r14, rcx` | `0xa0921edeadbbbb8c` |
| `0x1424ae5a4` | `cmp r8, rax`  | `0x8d206f0bd2baf90`  |
| `0x1424adff0` | `cmp r14, rax` | `0x84cb3a66ec92e5d6` |
| `0x1424ae003` | `cmp r14, rdx` | `0xed9c7c73e459a0ee` |
| `0x1424ae013` | `cmp r14, rdx` | `0xed9c7c73e459a0ed` |
| `0x1424ae5a4` | `cmp r8, rax`  | `0x5856ced35280d55e` |

`fmix64(IRP_MJ_*)` was tabulated for 0x00..0x1b and compared to every opaque hash: **0 matches**. The `[r12+0x198]` selector is therefore NOT a plain MurmurHash3 finalizer over the raw `IRP_MJ_*` byte — the VMENTER seed `0x374acc68cabbc9c5` is mixed in. Deny branch not recoverable from one symbolic path:

- 0 `STATUS_ACCESS_DENIED` (0xC0000022) literals in lifted body
- 0 `= 4` (FLT_PREOP_COMPLETE) qword writes
- 0 `= 3` (FLT_PREOP_DISALLOW_FASTIO) writes
- The only observable return value is `rax = 0x1` (`FLT_PREOP_SUCCESS_NO_CALLBACK`) on the single concretised path

**Devirt attempt summary** (`DEVIRT_CHAIN_1403f55b7.md`, 2893 insns, halt=top_level_ret):

- Final regs: `rax=0x1  rcx=0xa  rdx=0xae95d0fd3e40b68c  r12=0x600000000400`
- 2211 lifted statements
- 0 native `movzx r, byte ptr [rcx+off]` (no `FLT_CALLBACK_DATA.Iopb->MajorFunction` fetch visible)
- 0 `[rdx+off]` qword reads (no `FltObjects` field reads)
- 0 `cmpsb`/`repe cmps`/`pcmpeqb` (no native file-path compare)
- 1 `mov eax, imm` with FLT_PREOP_* range (the 1 return)

The DENY path remains blocked by VMP without per-condition symbolic path-splitting, live dynamic tracing, or full VMP-instruction decode keyed by `0x374acc68cabbc9c5`.

## Master dispatch table 1

- Span: **`0x1403137f8` .. `0x140318220`** (`.rdata`, 0x4a30 bytes = 2,374 QWORDs)
- File offset: `0x3121f8`
- Entry class: 100% `RUNTIME` (0 in-image pointers at static load)
- Stage 63: **1,758 of 2,374** slots used as call targets by 740 fmix64 wrappers across 2,995 call sites — the densest cluster, holds 92.8% of all 1,902 Stage-43 slots.
- Density: 0.741 slots per QWORD span.

First sample QWORDs:

```
0x1403137f8  9d425dc3f997a9af   wrappers: 0x14000aa94
0x140313800  540a93c084094a9a   wrappers: 0x14000b5aa
0x140313808  c255d0635949f668   wrappers: 0x14000b67c
0x140313820  17fe7b5cd5e2e6a8   wrappers: 0x14000f24c
0x140313828  19cc12a159c5fd71   wrappers: 0x14000f314
0x140313830  b867c708a0ed8e38   wrappers: 0x14000f5d0
0x140313838  c25f5d21f5c07b0c   wrappers: 0x14000f698
0x140313840  e27f2ce79ca35bfb   wrappers: 0x14000f9c6
```

Every non-NULL QWORD is either an encrypted pointer blob or a pre-computed fmix64 name-hash. Slots are overwritten by the dyn-resolver (`MmGetSystemRoutineAddress` + fmix64) during DriverEntry — but `MmGetSystemRoutineAddress` is NOT statically imported, so the first kernel API address must be obtained by walking `DriverObject->DriverSection -> LDR_DATA_TABLE_ENTRY -> PsLoadedModuleList` or by consuming an address written into dispatch slots by FltMgr during registration.

**Writers observed**: 20 rip-relative references into the table across 14 unique slot VAs from 11 enclosing functions. Zero in-image static writes — the resolver loop lives entirely inside the VMP VM.

## Master dispatch table 2

- Span: **`0x140318480` .. `0x140318b00`** (`.rdata`, 0x680 bytes = 208 QWORDs)
- All 208 QWORDs are non-pointer 64-bit opaque constants (fmix64 name-hash / seed constant pool, MinaMeow-style)
- 124 of 208 touched as call-slot operands by 41 (of 42) fmix64 wrappers
- 0 values match any known fmix64 output hash; 0 match any pdata fn start

Representative entries:

```
0x140318480 = 1d41a27113fe3f22  wrappers[1]: 0x14022e4c0  (holds 17 refs — the hottest)
0x140318488 = 00f698fcfe7a0542  wrappers[1]: 0x14022e4c0
0x140318500 = 94095e3e4fa2f4bc  wrappers[1]: 0x14022e4c0
0x140318568 = 550707245d9f6858  wrappers[1]: 0x140230118
0x140318838 = d6c1678a77686caf  wrappers[1]: 0x140239beb
0x140318af8 = a17b47b05a76ed9e  wrappers[1]: 0x140247066
```

**All 41 wrappers consume fmix64 M1 `0xff51afd7ed558ccd`; 0 use M2 `0xc4ceb9fe1a85ec53`** → MurmurHash3 fmix64-style with the first mixer only, consistent with the MinaMeow pattern.

Frame-size distribution of the 41 wrappers:
| frame | count |
|---:|---:|
| `0x28` | 15 |
| `0x38` | 7 |
| `0x20`,`0x30`,`0x98`,`0xb8` | 2 each |
| `0x60`,`0x78`,`0xc8`,`0x138`,`0x178`,`0x198`,`0x1a8`,`0x1b8`,`0x228`,`0x288`,`0x2a0` | 1 each |

Per-wrapper table-2 reference count: 18 wrappers touch exactly 1 slot, one wrapper (`0x14022e4c0`) touches 17; `0x14023e1ff` touches 12.

## API slot table clusters

Stage 63 reinterpreted the 1,902 scattered `.rdata` slots as entries in a small number of dense master dispatch tables. The clustering (gap `<= 0x100`):

| rank | range | span | slots | wrappers | call-sites | density |
|---:|---|---:|---:|---:|---:|---:|
| 1 | `0x1403137f8` .. `0x140318220` | `0x4a30` | **1,758** | 740 | 2,995 | 0.741 |
| 2 | `0x140318480` .. `0x140318b00` | `0x688`  | **124**   | 42  | 186   | 0.593 |
| 3 | `0x14031a3b0` .. `0x14031a428` | `0x80`   | 2 | 2 | 2 | 0.125 |
| 4 | `0x14031b3c0` .. `0x14031b480` | `0xc8`   | 2 | 2 | 2 | 0.080 |
| 5 | `0x1403192b8` | `0x8` | 1 | 1 | 1 | — |
| 6 | `0x140319800` | `0x8` | 1 | 1 | 1 | — |
| 7 | `0x1403199d8` | `0x8` | 1 | 1 | 1 | — |
| 8 | `0x140319c60` | `0x8` | 1 | 1 | 1 | — |
| 9 | `0x14031a098` | `0x8` | 1 | 1 | 1 | — |
| 10 | `0x14031a8b0` | `0x8` | 1 | 1 | 1 | — |
| 11 | `0x14031b7f0` | `0x8` | 1 | 1 | 1 | — |
| 12 | `0x14031b978` | `0x8` | 1 | 1 | 1 | — |

**Dispatcher clusters in `.text`** (jmp-stub tables that funnel into VMENTER handlers):

| rank | span | dispatchers |
|---:|---|---:|
| 1 | `0x1402471c0 .. 0x140247ac6` | 38 |
| 2 | `0x140247b90 .. 0x140248148` | 23 (**cluster #2** — contains the FLT pre-op jmp-stubs `0x140248068`, `0x14024809a`, `0x1402480e4`) |
| 3 | `0x140008de5 .. 0x140008f71` | 13 |
| 4 | `0x140012e40 .. 0x14001311e` | 8 |
| 5 | `0x1401716af .. 0x1401718e2` | 8 |
| 6 | `0x140005c2f .. 0x140005e3f` | 6 |
| 7 | `0x1400b77c3 .. 0x1400b783e` | 5 |
| 8 | `0x140165b9d .. 0x140165c6b` | 4 |
| 9 | `0x140167526 .. 0x1401675e6` | 4 |
| 10 | `0x14014cfad .. 0x14014d09f` | 3 |

Sample dispatcher entries from top cluster (`0x1402471c0..0x140247ac6`):

| VA | jmp → | setup head snippet |
|---|---|---|
| `0x1402471c0` | `0x14040b046` | `mov rax, [r12+0x40] ; mov rcx, [r12+0xa0]` |
| `0x140247236` | `0x1403d48ee` | `movabs rcx, 0xe63c8706e765bead` |
| `0x14024728e` | `0x140457a13` | `mov eax, 0x42a292 ; add rax, [r12+0xb8]` |
| `0x140247526` | `0x14046b8c5` | `movabs rcx, 0xf6233183390535be` |
| `0x1402475a1` | `0x1403c211c` | `movabs rcx, 0xe891c696882d595` |
| `0x14024761e` | `0x1403ab1e6` | `movabs rcx, 0x7ddab8c81c27debc` |
| `0x140247780` | `0x1403bf221` | `movabs rcx, 0x9b2523b65207e046` |
| `0x14024785c` | `0x1403f5138` | `movabs rcx, 0x94c8e3457e999528` |
| `0x14024798a` | `0x14039ead2` | `movabs rcx, 0xc21c72ec7667682f` |
| `0x140247a79` | `0x140487ecf` | `movabs rcx, 0xb63691708cc5a016` |

Jmp-target region distribution for the 38-entry cluster: 17 land in `0x140300000..0x1403fffff`, 21 in `0x140400000..0x1404fffff`.

**Wrappers-per-slot histogram** (across all 1,894 unique slots): every single slot is used by **exactly 1** wrapper. Architecture is NOT a shared resolver — it is 1,087 fmix64-wrappers, each with its own private set of table slots, each with its own inline fmix64 mixer, each with its own hash-derived offset arithmetic. The "distributed dispatcher" model.

## Native API callers (Nt* / Zw* / Ke* / Ps* / Ob*)

- **Native pdata functions (outside VMP blob)**: 1,509
- **fmix64-containing wrappers**: 1,087 (every one holds `movabs <reg>, 0xff51afd7ed558ccd`)
- **Inline M1 constant sites**: 1,088
- **Top dispatcher-wrapper fan-in**: `0x14014ff6f` (23 direct callers) — resolves two APIs back-to-back:

```
mov  rdx, qword ptr [rip + 0x1cac6f]   ; table_base_A
mov  r8,  qword ptr [rdx + rcx]        ; API_A = table_A[hash]
mov  r9,  qword ptr [rip + 0x1c638d]   ; table_base_B
sub  r9,  rdx                          ; API_B = base_B - delta
call r9
mov  r8,  qword ptr [rip + 0x1c6356]   ; table_base_C
sub  r8,  rax
call r8
```

**Top-20 fmix64 wrappers by fan-in**:

| rank | fn VA | direct callers |
|---:|---|---:|
| 1 | `0x14014ff6f` | 23 |
| 2 | `0x1401bd27e` | 2 |
| 3 | `0x1400f9498` | 2 |
| 4 | `0x140234022` | 1 |
| 5 | `0x1400438f0` | 1 |
| 6 | `0x14009010c` | 1 |
| 7 | `0x1400bd117` | 1 |
| 8 | `0x140043b16` | 1 |
| 9 | `0x1401803c2` | 1 |
| 10 | `0x14013b412` | 1 |
| 11 | `0x14008fd40` | 1 |
| 12 | `0x1401b0ddb` | 1 |
| 13 | `0x140104de8` | 1 |
| 14 | `0x1400bced8` | 1 |
| 15 | `0x140088fbd` | 1 |

**Native indirect-call inventory** (`.text` only, VMP blob excluded):
- Total native indirect calls: **5,775** (`call reg` = 4,293; `call [reg+off]` = 1,481; `call [rip+disp]` = 1)
- Unique rip-relative memory targets: **1,902**
- All 1,902 land in resolved-API slots in `.rdata`/`.data`

**Top-20 dyn-resolved API slots by caller fanout**:

| rank | slot VA | section | call sites |
|---:|---|---|---:|
| 1 | `0x140313e78` | `.rdata` | 35 |
| 2 | `0x140314970` | `.rdata` | 35 |
| 3 | `0x140315190` | `.rdata` | 22 |
| 4 | `0x140317b50` | `.rdata` | 22 |
| 5 | `0x140317ec8` | `.rdata` | 22 |
| 6 | `0x140314058` | `.rdata` | 20 |
| 7 | `0x140314138` | `.rdata` | 19 |
| 8 | `0x140315bc8` | `.rdata` | 19 |
| 9 | `0x140313d60` | `.rdata` | 18 |
| 10 | `0x140317780` | `.rdata` | 18 |
| 11 | `0x140317968` | `.rdata` | 18 |
| 12 | `0x140315c70` | `.rdata` | 17 |
| 13 | `0x1403142f0` | `.rdata` | 14 |
| 14 | `0x140315b30` | `.rdata` | 14 |
| 15 | `0x140317ad0` | `.rdata` | 14 |
| 16 | `0x1403139d8` | `.rdata` | 13 |
| 17 | `0x140318ae8` | `.rdata` | 13 |
| 18 | `0x1403158f0` | `.rdata` | 12 |
| 19 | `0x140315f00` | `.rdata` | 12 |
| 20 | `0x140317ca8` | `.rdata` | 12 |

**23 hash-resolve call sites** feeding the `0x14014ff6f` dispatcher. 5 unique hash values; most common `0x6e0ef6515c7010d0` and `0xffffffffffff` (mask). Representative:

| # | site VA | enclosing fn | hash imm64 |
|---:|---|---|---|
| 1 | `0x14003c555` | `0x14003c507` | `0x6e0ef6515c7010d0` |
| 2 | `0x140047a3f` | `0x1400479f8` | `0x6e0ef6515c7010d0` |
| 3 | `0x140066eca` | `0x140066e22` | `0xffffffffffff` |
| 6 | `0x1400f14de` | `0x1400f149b` | `0x6e0ef6515c7010d0` |
| 14 | `0x14017fe87` | `0x14017fdf3` | `0xf9cd9a34dcb2d10c` |
| 16 | `0x14017ff4c` | `0x14017feb3` | `0x458b65c3046edfb6` |
| 21 | `0x140216882` | `0x1402167e8` | `0x3b3185c5b6f3d8d0` |

Native pdata function list extracted: **1,059 native functions** (out of 5,602) — see `DRIVER_NATIVE_FN_LIST.md`. Representative anchor fns (from the first page of the list) include `0x14014ff6f`, `0x14027c200`, `0x14027c340`, `0x14027c3c0`, `0x14027c438` (entry), plus the IOCTL handler block `0x140248220..0x1402498d0`.

## IOCTL handler structures

All 15 IOCTLs are `DeviceType=0x22` (FILE_DEVICE_UNKNOWN), `Method=3` (METHOD_NEITHER). Under METHOD_NEITHER the I/O manager does NOT probe caller buffers — probing is the driver's responsibility, yet **`ProbeForRead` / `ProbeForWrite` are NOT in the driver's IAT** (the IAT has one symbol: `FltRegisterFilter`). Either probes are resolved via the fmix64/`MmGetSystemRoutineAddress` hashed-name resolver, or they are entirely absent (security bug) — static evidence cannot distinguish.

| IOCTL | Handler VA | File offset | Insns | Struct size | Field offsets | Tag cmp |
|-------|-----------:|-------------|------:|------------:|---------------|:-------:|
| `0x22E007` | `0x1400C79C0` | `0xC6DC1` | 234 | 72 | 0x8, 0x10, 0x18, 0x28, 0x30, 0x38, 0x40 | no |
| `0x22E00F` | `0x1400C74A3` | `0xC68A6` | 296 | 448 | 0x10, 0x40, 0x88, 0x1B8 | no |
| `0x22E017` | `0x1400CAEC2` | `0xCA2C3` | 223 | 3 | 0x2 | no |
| `0x22E01B` | `0x1400CB391` | `0xCA797` | 243 | 432 | 0x1A8 | no |
| `0x22E01F` | `0x1400CB637` | `0xCAA37` | 240 | 432 | 0x1A8 | no |
| `0x22E023` | `0x1400CC32F` | `0xCB735` | 198 | 104 | 0x40, 0x48, 0x50, 0x58, 0x60 | no |
| `0x22E043` | inline / unresolved | — | — | — | — | — |
| `0x22E047` | `0x1400CC729` | `0xCBB2D` | 238 | 64 | 0x3C | yes (`cmp [rdx+0x8], 0`) |
| `0x22E04B` | `0x1400576E6` | `0x56AEB` | 184 | 16 | 0x8 | no |
| `0x22E04F` | `0x1400CD26C` | `0xCC66F` | 226 | — | (no field accesses in first 0x400 B) | no |
| `0x22E053` | `0x1400CD4FA` | `0xCC901` | 226 | 16 | 0x2, 0x8 | yes (`cmp [rdx+0x8],0` + `cmp [rdx+0x2],0`) |
| `0x22E05B` | `0x1400CD89E` | `0xCCCA3` | 224 | 24 | 0x2, 0x4, 0x8, 0x10 | no |
| `0x22E063` | `0x1400CDD2E` | `0xCD135` | 172 | 77 | 0x49 | no |
| `0x22E067` | `0x1400CE12D` | `0xCD52F` | 208 | 8 | 0x4 | no |
| `0x22E06B` | `0x1400CE405` | `0xCD808` | 167 | 16 | 0x8 | no |

Direct/IAT-shaped call targets observed from the handlers: `0x14027BF40`, `0x1402482A0`, `0x140248220`, `0x14027BE40`, `0x14027C200` — these are the driver's shared post-handler trampolines.

**Probe audit**: 14/14 analysed handlers show NO observable ProbeForRead/Write in the first 0x400 B. Every handler reaches user-pointer dereference through one or more indirect `call rax` sites; crafted user pointers could coerce the driver into reading/writing kernel addresses (IRQL-sensitive BSOD at minimum, EoP primitive at worst) — unless the probe is behind the fmix64 resolver, which static analysis cannot confirm.

## Detection callbacks (process/thread/image/registry/ob)

The eight documented §8 callback bodies — found in `.text` per `EAC_COMPLETE_DETECTION_MAP.md` §8:

| Callback VA | API | Category |
|---|---|---|
| `0x14006787c` | `PsSetCreateProcessNotifyRoutineEx` | Injection prevention (process) |
| `0x140067f68` | `PsSetCreateThreadNotifyRoutine` | Injection prevention (thread) |
| `0x1400684c6` | `PsSetLoadImageNotifyRoutine` | Injection prevention (image load) |
| `0x1400ea9b9` | `ObRegisterCallbacks` pre-operation | Injection prevention (object handle) |
| `0x1400ebd81` | `ObRegisterCallbacks` post-operation | Injection prevention (object handle) |
| `0x140225088` | `CmRegisterCallbackEx` | Registry watchlist |
| `0x140058b45` | `KeBugCheckReasonCallback` Reason=1 | Memory scan / anti-dump |
| `0x1400a1120` | `KeBugCheckReasonCallback` Reason=2 | Memory scan / anti-dump |

Enumeration method (Stage 116): scan every `lea <reg>, [rip+disp32] → .text`, locate the nearest subsequent indirect call within 48 insns, walk back ≤0x80 B for `movabs <argreg>, imm64` matching the 1,059-entry fmix64 preimage-hash pool. Results:

| Metric | Count |
|---|---:|
| fmix64 preimage hash-pool size | 1,059 |
| `lea reg, [rip -> .text]` sites scanned | 576 |
| Registrations with indirect-call site resolved | 254 |
| Registrations landing on a KNOWN §8 callback | **0** |

Because the actual `call <api>` happens inside VMProtect-virtualised flow, the outer indirect-call site does not name the kernel API textually — the fmix64 preimage-hash pool and the §8 callback-VA table together name it. First 50 "other LEA → .text" sites show reasonable fan-out to the known `0x14014ff6f` dispatcher (it appears as `lea reg, [0x14014ff6f]` from 20+ enclosing fns), plus LEA targets for cluster-1 dispatcher stubs `0x1402475e7`, `0x140247526`, `0x14024761e`.

## Murmur/fmix register distribution pattern

**1,176 total native sites** load the MurmurHash3 fmix64 M1 constant `0xFF51AFD7ED558CCD` via `movabs`. Target-register distribution:

| Target register | Count | % |
|---|---:|---:|
| `rax` | 619 | 52.64% |
| `r8`  | 163 | 13.86% |
| `rdx` | 158 | 13.44% |
| `r9`  | 111 |  9.44% |
| `r10` |  63 |  5.36% |
| `r11` |  37 |  3.15% |
| `rsi` |  12 |  1.02% |
| `rdi` |  10 |  0.85% |
| `rcx` |   2 |  0.17% |
| `rbx` |   1 |  0.09% |

`rax` is dominant — the canonical "scratch for `imul`" register, consistent with the inline mixer pattern `movabs rax, 0xff51afd7ed558ccd ; imul <hash_reg>, rax`. M2 constant `0xc4ceb9fe1a85ec53` is unused — only the first mixer runs (classic fmix64-truncated / MinaMeow).

## Reachability from DriverEntry

- DriverEntry (`0x14046e812`) reaches **1** function via direct-call edges
- CRT prologue (`0x14027c438`) reaches **1** function via direct-call edges
- **5,601 of 5,602** fns are NOT reachable from CRT via direct calls

Depth 0 contains 1 fn — all remaining 5,601 are reached only via VMP indirect dispatch (VMP CFG flattening). Static reachability is essentially useless here; the true call graph lives in VM bytecode.

## Crypto candidates

**339 functions** show heavy `xor + imul` activity (candidate hash/cipher cores or VMP arithmetic chains). Top 30:

| VA | size (B) | xor | imul | movabs |
|---|---:|---:|---:|---:|
| `0x1400c7788` | 14,753 | 443 | 267 | 294 |
| `0x1401ef684` | 21,002 | 338 | 276 | 310 |
| `0x14000bb97` | 10,772 | 329 | 253 |  83 |
| `0x140101398` |  7,106 | 289 | 203 |  94 |
| `0x1400ee067` |  6,666 | 279 | 195 | 163 |
| `0x14022bf08` |  9,422 | 190 | 168 | 238 |
| `0x140245448` |  5,962 | 193 | 155 | 164 |
| `0x14020065c` | 15,594 | 175 | 150 | 200 |
| `0x1401236a4` | 10,744 | 188 | 135 | 182 |
| `0x140033aa0` | 13,314 | 196 | 126 | 145 |
| `0x140026f10` | 13,503 | 197 | 123 | 157 |
| `0x14012609c` | 10,280 | 177 | 130 | 184 |
| `0x140038566` |  5,549 | 191 | 115 |  95 |
| `0x140030c9e` | 11,778 | 173 |  97 | 126 |
| `0x1400e7799` |  5,081 | 198 |  68 |   0 |
| `0x140213286` |  5,743 | 147 | 119 | 118 |
| `0x1401d9c7d` |  6,394 | 148 | 115 | 117 |
| `0x1400f9498` |  3,930 | 137 | 122 |  76 |
| `0x14011d6a8` | 10,632 | 156 | 101 |  83 |
| `0x140068ad2` |  9,537 | 156 |  82 |   0 |
| `0x14016a2c3` |  4,893 | 127 | 111 | 128 |
| `0x14001fe4e` |  6,096 | 128 | 108 | 139 |
| `0x1400aa816` |  3,510 | 130 |  77 |  60 |
| `0x14022e4c0` |  3,070 | 107 |  89 |  90 |
| `0x1400cdbd2` |  4,324 | 113 |  80 |  85 |
| `0x140058607` |  3,559 |  94 |  90 |  99 |
| `0x1401a367d` |  3,187 | 106 |  76 |   0 |
| `0x14017bf7e` |  4,638 |  95 |  81 | 137 |
| `0x14003fa4f` |  3,613 |  83 |  90 | 108 |
| `0x1400d92b5` |  3,207 |  98 |  73 |   0 |

+ 309 more (see `DRIVER_CRYPTO_CANDIDATE_FNS.md`).

Note: much of this is VMP's own XOR+IMUL avalanche chain (K1/K2 hash mixing inside the VM), NOT dedicated crypto primitives. Separating true crypto from VMP arithmetic requires behavioural tracing.

## Orphan big fns

**530 orphan functions** (zero static callers, size > 500 B) — reached only via VMP indirect dispatch or as callback entry points. Top 30 by size:

| VA | size (B) | out-edges |
|---|---:|---:|
| `0x140385000` | 31,744 | 0 (**unnamed exec section head**) |
| `0x1401ef684` | 21,002 | 34 |
| `0x1402058f2` | 19,905 | 49 |
| `0x14020065c` | 15,594 | 16 |
| `0x1400c7788` | 14,753 | 11 |
| `0x140026f10` | 13,503 | 33 |
| `0x140033aa0` | 13,314 | 27 |
| `0x1401288c4` | 12,897 | 24 |
| `0x1401fa019` | 12,205 | 36 |
| `0x140030c9e` | 11,778 | 25 |
| `0x1401e4eea` | 10,905 | 24 |
| `0x1401eadcf` | 10,828 | 24 |
| `0x14000bb97` | 10,772 | 11 |
| `0x1401236a4` | 10,744 | 21 |
| `0x14011d6a8` | 10,632 | 41 |
| `0x14012609c` | 10,280 | 16 |
| `0x1401b2db2` | 10,125 | 25 |
| `0x140068ad2` |  9,537 | 34 |
| `0x14022bf08` |  9,422 | 0  |
| `0x14002acb8` |  7,800 | 23 |
| `0x140101398` |  7,106 | 2 |
| `0x1400ee067` |  6,666 | 25 |
| `0x1401d9c7d` |  6,394 | 5 (strs:8 — the device-ID formatter) |
| `0x14001fe4e` |  6,096 | 7 |
| `0x140245448` |  5,962 | 27 |
| `0x140213286` |  5,743 | 11 |
| `0x140046024` |  5,717 | 0 |
| `0x1400c26c2` |  5,713 | 0 |
| `0x1401c8d7c` |  5,675 | 0 |
| `0x1400903c6` |  5,648 | 0 |

**Heavy indirect-call fns** (>5 indirects; 243 total) — top 10:

| VA | size (B) | indirect | direct |
|---|---:|---:|---:|
| `0x1402058f2` | 19,905 | 121 | 49 |
| `0x14020065c` | 15,594 | 115 | 16 |
| `0x1401ef684` | 21,002 | 108 | 34 |
| `0x140026f10` | 13,503 |  97 | 33 |
| `0x140033aa0` | 13,314 |  96 | 27 |
| `0x14022bf08` |  9,422 |  90 |  0 |
| `0x140030c9e` | 11,778 |  88 | 25 |
| `0x1401288c4` | 12,897 |  87 | 24 |
| `0x1401e4eea` | 10,905 |  81 | 24 |
| `0x1401eadcf` | 10,828 |  81 | 24 |

## String-referencing fns deep

Only **6 of 5,602 fns reference plaintext strings** — the rest are VMP-protected with no plaintext data. These 6 are the only high-value static anchors. Every one begins with the fmix64 M1 load `movabs rax, 0xff51afd7ed558ccd`.

| Fn VA | Size (B) | Strings referenced |
|---|---:|---|
| `0x140019d68` | 1,551 | `A:gameid=` (site `0x14001a22b` → `0x1402db6c8`) |
| `0x14016a2c3` | 4,893 | `W:\EasyAntiCheat_EOS\` (site `0x14016a743` → `0x14031d47e`) |
| `0x1401d9c7d` | 6,394 | 8 formatters — device/hw ID emitters: `W:CD:%u`, `W:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x`, `W:%u.%u.%u.%u`, `W:%02x:%02x:%02x:%02x:%02x:%02x`, `W:%016llx-%016llx`, `W::lun=%llx`, `W:MBR:%08x`, `W:Part:%u` |
| `0x1401f99d3` | 657 | `W:AuthRoot`, `W:FlightRoot`, `W:ROOT`, `W:TrustedAppRoot` (cert-store names) |
| `0x1401f9f9e` | 123 | `W:%s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\` |
| `0x140275900` | 4,567 | `A: identity` |

**Per-fn prologue fingerprint** (byte-exact from `0x140019d68`):

```asm
0x140019d68  push r15 .. push rbx          ; 8 callee-saved regs
0x140019d74  sub rsp, 0xa8
0x140019d81  movabs rax, 0xff51afd7ed558ccd  ; fmix64 M1
0x140019d8e  imul r12, rax                   ; hash mix
0x140019d95  shr r8, 0x20                    ; high-32 extract
0x140019d9c  shr rcx, 0x3c ; shr r8, cl      ; variable-shift
0x140019dc6  xor r12, r8  ; imul r12, rax    ; second avalanche
0x140019dcd  xor r12, rsi                    ; mix caller's r8 arg
...
0x140019e1d  mov r8, qword ptr [rip + 0x2f9b0c]  ; → 0x140313930 (slot in master table 1)
0x140019e24  sub r8, rax
0x140019e27  call r8                           ; dyn-resolved kernel API
```

Every one of the 6 strings-touching fns follows this shape: inline fmix64 → slot load → `sub reg, hash_delta` → `call reg`. The strings are plaintext because they feed `RtlStringCchPrintf`-style formatters — the OTHER end of the resolver — not because the fn itself is unprotected.

Driver plaintext inventory summary:

- ASCII strings (6+ chars): **13,401** (overwhelmingly VMP garbage — e.g. `!!/8.`, `!~^pH1`, `" \YL1`, trailing noise from random VM bytecode)
- Wide UTF-16LE strings (6+ chars): **45**

**High-value wide strings** (VS_VERSION_INFO + certificate / anti-cheat markers):

```
Easy Anti-Cheat (EOS)
Easy Anti-Cheat (EOS) driver
EasyAntiCheat Oy
EasyAntiCheat_EOS.sys
Copyright Epic Games, Inc. All Rights Reserved.
CertCheck         SoftpubAuthenticode
Certificate       SoftpubCheckCert
AuthRoot          SoftpubCleanup
FlightRoot        SoftpubInitialize
TrustedAppRoot    SoftpubLoadMessage
ROOT              SoftpubLoadSignature
                  WintrustCertificateTrust
00AAC56B-CD44-11D0-8CC2-00C04FC295EE   (WINTRUST_ACTION_GENERIC_VERIFY_V2)
F750E6C3-38EE-11D1-85E5-00C04FC295EE   (WINTRUST_ACTION_GENERIC_CERT_VERIFY)
\??\UNC\\\.\\\?\
\EasyAntiCheat_EOS\
%s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\
DriverCleanupPolicy
DriverFinalPolicy
DriverInitializePolicy
Initialization
MBR:%08x
Part:%u
:lun=%llx
%016llx-%016llx
%u.%u.%u.%u
%02x:%02x:%02x:%02x:%02x:%02x
%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x  (IPv6)
040904b0                                                                  (langid + codepage)
```

The `SoftpubAuthenticode` / `SoftpubCheckCert` / `WintrustCertificateTrust` set, paired with the two Wintrust GUIDs, confirms the driver does Authenticode-style signature verification of foreign modules (likely to detect cheat drivers or verify its own module chain). `MBR:%08x` + `Part:%u` + `:lun=%llx` + `%016llx-%016llx` + IPv6 formatter pin fn `0x1401d9c7d` as the **hardware/storage fingerprint emitter** feeding §1 Hardware Fingerprinting.
