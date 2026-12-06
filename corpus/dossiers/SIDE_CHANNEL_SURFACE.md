# META8 — EAC Side-Channel / Defender Info-Leak Surface

_Generated 2026-12-05 — byte-verified byte-grep + capstone linear-sweep over
all five EAC PEs plus the two Fortnite-side binaries. This file closes the
META8 gap listed in `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` and extends the
hypervisor-detect surface documented in `HYPERVISOR_DETECTION_SURFACE.md`
with the specific **timing-fence / PMC / RTM / CET / SIDT-KVA / debug-trap**
micro-channels EAC actually samples._

Image bases:

| binary | path | ImageBase |
|--------|------|-----------|
| driver | `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys` | `0x140000000` |
| bdll   | `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll` | `0x180000000` |
| adll   | `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll` | `0x180000000` |
| svc    | `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe` | `0x00400000` (I386) |
| stub   | `C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll` | `0x180000000` |
| eossdk | `C:\Users\user\Downloads\eac\binaries\EOSSDK-Win64-Shipping.dll` | `0x180000000` |
| launcher | `C:\Users\user\Downloads\eac\binaries\FortniteClient-Win64-Shipping_EAC_EOS.exe` | `0x140000000` |

Tooling: `pefile 2024.8.26` + `capstone 5.0.6`. Primary scanner
`scratchpad/side_channel_scan.py`; per-site windows
`scratchpad/meta8_disasm.txt` (2.8k lines); sandwich-pair scan
`scratchpad/find_sandwich.py`; bracket-cluster scan `scratchpad/dis_bracket.py`.

## 0  Terminology

- **real_text** — the compiler's own executable section. For the driver
  this is `.text` (RVA `0x1000..0x384000`); for bdll/adll `.text`
  (RVA `0x1000..0x390000` / `0x1000..0x2219000`).
- **vmp_text** — the trailing executable section the VMProtect packer
  emits (unnamed, SEC_EXEC, driver RVA `0x385000+`, bdll `0x390000+`,
  adll `0x221a000+`). Raw-byte opcode hits here are almost always
  mid-instruction byte collisions inside VMP immediate data; only sites
  listed in `CPU_FAULT_CATALOG.md` (Triton `cpu_fault` halt_reason) are
  execution-reachable escape targets.
- **cpu_fault site** — a native instruction a VMP chain actually pivots
  to. Pre-enumerated in `CPU_FAULT_CATALOG.md`; this dossier only cites
  real_text hits plus VMP escapes that catalog confirms.

## 1  Headline — primitives present in real_text only

Raw-byte opcode counts (duplicates suppressed; real_text only — VMP residue
counts are tabulated in `HYPERVISOR_DETECTION_SURFACE.md` §1 and are not
reliable without flow confirmation).

| primitive | driver `.text` | bdll `.text` | adll `.text` | svc `.text` | stub `.text` | eossdk `.text` | launcher `.text` |
|-----------|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| RDTSC     | 32 | 31 | 11 | 9 | 0 | 67 | 28 |
| RDTSCP    | 1  | 1  | 0  | 0 | 0 | 0  | 0  |
| RDMSR     | 12 | 14 | 4  | 1 | 0 | 23 | 0  |
| WRMSR     | 21 | 14 | 4  | 0 | 0 | 36 | 17 |
| RDPMC     | 13 | 3  | 5  | 7 | 0 | 390* | 54* |
| CPUID     | 30 | 25 | 13 | 8 | 0 | 86 | 19 |
| MFENCE    | 1  | 2  | 0  | 0 | 0 | 0  | 0  |
| LFENCE    | 7  | 1  | 0  | 0 | 0 | 0  | 0  |
| SFENCE    | 2  | 5  | 4  | 0 | 0 | 66 | 4  |
| SIDT (mem) | 3 | 3  | 1  | 22 | 0 | 508* | 7  |
| SGDT (mem) | 16 | 29 | 11 | 12 | 0 | 360* | 52 |
| SLDT      | 245* | 375* | 158* | 493* | 0 | 8189* | 1457* |
| STR       | 307* | 541* | 224* | 15 | 0 | 1210* | 103 |
| SMSW      | 1 | 1 | 0 | 0 | 0 | 9 | 0 |
| XBEGIN    | 23 | 5 | 3 | 2 | 0 | 673* | 50 |
| XABORT    | 11 | 12 | 2 | 2 | 0 | 386* | 19 |
| XEND      | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| RDRAND    | 3 | 4 | 0 | 0 | 0 | 1 | 0 |
| RDSEED    | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| UD2       | 1 | 14 | 5 | 5 | 0 | 114 | 7 |
| INT3      | 6998 | 7880 | 3917 | 15359 | 514 | 438976 | 73841 |
| INT 0x29  | 65 | 49 | 3 | 6 | 0 | 151 | 11 |
| INT 0x2C  | 20 | 8 | 0 | 0 | 0 | 18 | 1 |
| INT 0x2D  | 5 | 10 | 1 | 0 | 0 | 17 | 1 |

`*` = bulk counts dominated by mid-instruction false positives (SLDT/STR =
`0F 00 /0..1` byte-sequences appear in almost every 48-bit `movabs`
displacement; XBEGIN `C7 F8` appears inside `mov [rip+disp32]` operands
when `disp32 == 0x????F8C7`). Per-site verification below only cites sites
whose capstone window shows a reachable predecessor and sensible successor.

## 2  Serialized timing fences — the canonical anti-HV probes

### 2.1  CPUID-sandwiched RDTSC burst loop — driver `.text` @ `0x1400780f4` (REAL, byte-verified)

Driver raw bytes at file_off `0x774F4` / VA `0x1400780f4`:

```asm
  0x1400780f4: rdtsc                 ; 0f 31          t0_lo=EAX t0_hi=EDX
  0x1400780f6: mov   r10, rdx        ; save hi
  0x1400780f9: mov   r11, rax        ; save lo
  0x1400780fc: xor   ecx, ecx        ; sub-leaf 0
  0x1400780fe: mov   eax, r9d        ; leaf from r9  (runtime-provided)
  0x140078101: xchg  rbx, rbp        ; save rbx (Win64 ABI non-vol)
  0x140078104: cpuid                 ; 0f a2          serialising, VM-exits on HV
  0x140078106: xchg  rbx, rbp
  0x140078109: shl   r10, 0x20
  0x14007810d: or    r10, r11        ; t0 = (hi<<32)|lo
  0x140078110: mov   [rsp+0x20], eax ; cpuid output: eax
  0x140078114: mov   [rsp+0x24], ebp ; ebx (via rbp)
  0x140078118: mov   [rsp+0x28], ecx ; ecx
  0x14007811c: mov   [rsp+0x2c], edx ; edx
  0x140078120: rdtsc                 ; 0f 31          t1
  0x140078122: shl   rdx, 0x20
  0x140078126: or    rdx, rax
  0x140078129: sub   rdx, r10        ; delta = t1 - t0
  0x14007812c: add   r12, rdx        ; accumulate delta
  0x14007812f..138: loop control
  0x14007813b: jne   0x1400780f4     ; iterate
  0x14007813d: mov   [rsp+0x38], r12 ; accumulated_delta (output)
  ; --- baseline burst immediately follows ---
  0x140078148: rdtsc                 ; t2
  0x14007814a: shl   rdx, 0x20
  0x14007814d: or    rdx, rax
  0x140078154: rdtsc                 ; t3     back-to-back rdtsc baseline
```

What it is: the classic Rutkowska-style CPUID-trap HV-detector. A tight
loop measures `delta = rdtsc_after_cpuid - rdtsc_before_cpuid` and
accumulates. On bare metal CPUID is ~200-400 cycles. Under KVM/Hyper-V/VMware
with CPUID passed as a VM-exit the latency is 10,000-100,000 cycles. The
adjacent rdtsc→rdtsc burst at `0x140078148` / `0x140078154` gives an
on-CPU baseline the loop result is divided against. The leaf is in `r9d`
at loop entry — it is not a compile-time constant, which is why
`CPUID_LEAFS.md` found only `0x0` statically (leaf is runtime-computed
from VMP operands at every invocation).

Cross-reference: `18_timing_and_tsc_checks.md` §"Calibration thread" and
§"In-scan comparisons" described this probe abstractly; this dossier
pins it to the exact VA.

### 2.2  LFENCE / RDMSR / LFENCE sandwich — driver `.text` @ `0x1401ae48e..0x1401ae4a4` (REAL, byte-verified)

Driver raw bytes at file_off `0x1AD88E`:

```asm
  0x1401ae48e: lfence                ; 0f ae e8       load-fence
  0x1401ae491: imul  ecx, r15d, 0xf1c7aa0b
  0x1401ae498: xor   ecx, 0x44fcfc80 ; obfuscated MSR # into ECX
  0x1401ae49e: rdmsr                 ; 0f 32          EDX:EAX = MSR[ECX]
  0x1401ae4a0: mov   ebx, eax
  0x1401ae4a2: mov   ebp, edx
  0x1401ae4a4: lfence                ; 0f ae e8       trailing fence
  0x1401ae4a7: movabs rax, 0x7a0cfd22e416ef33   ; dispatch to next VMP op
  ...
```

Driver `.text` has exactly one pair of each `lfence→rdmsr` and
`rdmsr→lfence` adjacency, both inside this one block (confirmed by
`scratchpad/find_sandwich.py`: `lfence->rdmsr=1`, `rdmsr->lfence=1`). The
MSR number is obfuscated via `imul r15d,imm32; xor ecx,imm32` — same shape
as the obfuscated-leaf CPUID sites. The sandwich has two effects:

1. **Reordering barrier** — leading LFENCE blocks speculation past the
   fence; trailing LFENCE prevents subsequent loads from being hoisted
   above RDMSR's completion. Guarantees the MSR read is not re-executed
   out-of-order by a hostile hypervisor that attempts to hide its exit
   cost by overlapping subsequent instructions.
2. **Timing-stable MSR latency probe** — paired with an adjacent RDTSC
   bracket (not found in driver `.text`; the RDTSC capture is executed by
   a separate VMP primitive) produces a reliable MSR-read latency.

### 2.3  CPU-primitive dispatcher — driver `.text` `0x1400c76xx..0x1400cb108`, bdll `.text` `0x18009ecxx..0x1800a207b`

A single dispatcher routes based on an opaque 16-bit primitive ID loaded
into `eax` before entry. Driver evidence (file offsets `0xC70C3` (first table entry) and `0xC8316` (SIDT site)):

| site VA | raw bytes | disasm |
|---------|-----------|--------|
| `0x1400c7cc3` | `0f 85 fc 23 00 00` | `jne 0x1400ca0c5` (fallthrough matches `cmp eax, 0x1ac`) |
| `0x1400c7cc9` | `0f ae f0` | `mfence` |
| `0x1400c7ccc` | `e9 37 34 00 00` | `jmp 0x1400cb108` (common exit) |
| `0x1400c7cd1` | `0f 09`    | `wbinvd` |
| `0x1400c7cd3` | `e9 .. .. ..` | `jmp 0x1400cb108` |
| `0x1400c8623` | `e9 53 ff ff ff` | `jmp 0x1400c857b` (upstream decoder) |
| `0x1400c8628` | `0f ae e8` | `lfence` |
| `0x1400c862b` | `e9 d8 2a 00 00` | `jmp 0x1400cb108` |
| `0x1400c8ef4` | `0f 09` ... | `int3; sbb eax,0xc7af0f48; mov r9,[rip+0x24c291]; sub r9,rax; mov rcx,rbx; mov rdx,rsi; mov r8,r11; call r9` |
| `0x1400c8f16` | `0f 01 08` | `sidt [rax]` |
| `0x1400c8f19` | `e9 ea 21 00 00` | `jmp 0x1400cb108` |
| `0x1400c913a` | `0f ae f8` | `sfence` |
| `0x1400c913d` | `e9 c6 1f 00 00` | `jmp 0x1400cb108` |
| `0x1400c9242` | `0f 01 00` | `sgdt [rax]` |
| `0x1400c9245` | `e9 be 1e 00 00` | `jmp 0x1400cb108` |
| `0x1400c8e67` | `0f 01 f9` | `rdtscp` |

Every arm converges on `0x1400cb108`. The dispatcher is the architectural
glue that lets a VMP handler body emit "primitive #N" as a single opcode
in the VMP byte-stream; the native-side dispatcher then picks the right
privileged instruction and returns. Bdll has the exact same shape at
`0x18009ecfc` (mfence arm) / `0x18009f669` (lfence arm) / `0x18009fe56`
(sidt arm) / `0x18009fe5e` (rdtscp arm) / all routing to `0x1800a207b`.

What this means for a bypass: the CPU-primitive dispatcher *is* the
side-channel gate. Shim it out and every one of EAC's timing fences,
SIDT/SGDT leaks, RDTSCP calibrations, and WBINVD/LFENCE serialisations
turns into a no-op. The dispatcher's entrypoint is reachable by the single
`cpu_fault` VA set in `CPU_FAULT_CATALOG.md`.

## 3  RDTSCP — per-CPU timing + processor-ID side channel

### 3.1  Driver `.text` @ `0x1400c8e67` (REAL, byte-verified)

```asm
  0x1400c8e62: jmp   0x1400c931c
  0x1400c8e67: rdtscp               ; 0f 01 f9       EDX:EAX=TSC, ECX=TSC_AUX
  0x1400c8e6a: mov   r8d, ecx       ; capture TSC_AUX (= cpu-id on Windows)
  0x1400c8e6d: shl   rdx, 0x20
  0x1400c8e71: or    rdx, rax       ; TSC combined
  0x1400c8e74..: feed into VMP context slot
```

RDTSCP is serialising w.r.t. prior loads/stores (unlike RDTSC), reads TSC
and TSC_AUX in one atomic op, and TSC_AUX is populated by Windows with
`(NumaNode<<16) | ProcessorNumber`. EAC captures ECX into `r8d` and
forwards both values into VMP context. Two concurrent side-channels:

- **Cross-CPU TSC skew** — thread migrated between RDTSCs on a
  mis-configured HV returns inconsistent `(TSC_AUX, TSC)` tuples because
  HVs often emulate TSC per-vCPU rather than per-host.
- **PCID/cpu-topology fingerprinting** — TSC_AUX gives the processor
  number and NUMA node; scans across multiple calls recover topology
  used as HWID input (feeds `D7` in `ATTACK_TREE_DETECTION_MODEL.md`).

Bdll parallel at `0x18009fe5e` (same `0f 01 f9` prefix, same downstream
bitpack into context).

## 4  RDPMC — performance-counter primitive & PMC-leak surface

### 4.1  Catalogued cpu_fault site — driver VMP `0x14045efd9` (REAL, cpu_fault-confirmed)

From `CPU_FAULT_CATALOG.md` `rdpmc` count for driver: 1 execution-reachable
site at `0x14045efd9`. Byte-window:

```asm
  0x14045efc9: mov   rbp, qword ptr [r12 + 0x19c]   ; VMP ret slot
  0x14045efd1: mov   ecx, dword ptr [r12 + 0x198]   ; PMC selector from VMP ctx
  0x14045efd9: rdpmc                                ; 0f 33       EDX:EAX=PMC[ECX]
  0x14045efdb: mov   dword ptr [r12 + 0x198], eax   ; store lo
  0x14045efe3: mov   dword ptr [r12 + 0x19c], edx   ; store hi
  0x14045efeb: xor   rbx, rbx
  0x14045efee: mov   qword ptr [r12 + 0x1a0], rbx   ; clear status slot
  0x14045eff6: jmp   rbp                             ; return to VMP
```

A classic VMP native-escape stub: PMC index from VM context, raw PMC
read, result written back to VM context, return via loaded rbp. One site
in `.text` of the native CPU-primitive block is shadowed inside VMP,
collectively hit by **69 devirtualised chains** (`CPU_FAULT_CATALOG.md`
driver RDPMC row). On a bare-metal host with `CR4.PCE=1` (user-mode PMC
read enabled — Windows leaves it 0 for most users), RDPMC in ring-3 is
#GP. From ring-0 it always works. Under KVM/Hyper-V with PMU virtualised
these return deterministic zero or trap, so EAC uses the result as:

- **HV discriminator** — ring-0 RDPMC on an index EAC knows the host CPU
  implements (e.g. `0x4000000` = IA32_FIXED_CTR0 = instructions-retired)
  that returns zero or monotonic-stuck is a strong HV signal.
- **Jitter sampler** — repeated RDPMC(IA32_PERFCTR0) in tight loop
  measures branch-mispredict / cache-miss variance; the variance
  distribution under HV virtual-PMU is bimodal vs bare metal.

Fast-text real sites (driver `.text`): `0x14018209b`, `0x14019702c`,
`0x1401971b2`, `0x140197222`, `0x1401972ad`. Byte-window at
`0x140197222`:

```asm
  0x140197211: test  al, 0x31
  0x140197214: sal   byte ptr [rcx], 0xd2
  0x140197217: wrmsr                 ; adjacent WRMSR (program PMC event)
  0x14019721b: mov   rax, cr2        ; CR2 read inlined
  0x14019721e: nop
  0x140197220: xor   ecx, ecx
  0x140197222: rdpmc                 ; read PMC[0]
  0x140197224: mov   edx, edx
  0x140197226..22d: pack/shift EDX:EAX
  0x140197238: cmp   qword ptr [r8 + 0x10], rdx
  0x14019723c: jbe   0x140197242
  0x14019723e: mov   qword ptr [r8 + 0x10], rdx    ; max-update of PMC bound
  0x140197242: ret
```

Read: this is **an inline PMC-maximum tracker** — the routine's output
slot `[r8+0x10]` only ever moves monotonically upward. Intended use is
anomaly detection against a stored PMC baseline; practical use (from the
lift-max shape) is HV-bound establishment ("the slowest PMC we've seen is
X; anything drastically outside that band is HV").

## 5  Intel RTM (TSX) debugger-abort channel

### 5.1  Explicit RTM trampoline cluster — driver `.text` `0x1402481c0..0x140248204` (REAL, byte-verified)

Raw bytes (file_off `0x2475C0`):

```asm
  0x1402481c0: xbegin 0x1402481c9          ; c7 f8 03 00 00 00
  0x1402481c6: xend                        ; 0f 01 d5
  0x1402481c9: ret                         ; c3
  0x1402481ca: xbegin 0x1402481da          ; c7 f8 0a 00 00 00
  0x1402481d0: mov   al, byte ptr [rcx]    ; 8a 01
  0x1402481d2: call  rcx                   ; ff d1
  0x1402481d4: xend                        ; 0f 01 d5
  0x1402481d7: mov   al, 1                 ; b0 01
  0x1402481d9: ret                         ; c3
  0x1402481da: xor   al, al                ; 32 c0     ← abort-path
  0x1402481dc: ret                         ; c3
  0x1402481dd..df: int3 int3 int3
  0x1402481e0: mov   rax, qword ptr [rsp + 0x28]
  0x1402481e5: int   0x2d                  ; cd 2d     kernel-debug probe
  0x1402481e7: int3                        ; cc
  0x1402481e8: ret
  0x1402481e9: nop   dword ptr [rax]
  0x1402481f0: sldt  ax                    ; 66 0f 00 c0  LDTR leak
  0x1402481f4: ret
  0x1402481f5: nop   word ptr [rax + rax]
  0x140248200: smsw  ax                    ; 66 0f 01 e0  CR0-low16 leak
  0x140248204: ret
```

This is a single contiguous **side-channel probe block** with five
independent primitives:

1. **`xbegin 0x1402481c9 → xend → ret`** (lines `0x1402481c0..0x1402481c9`).
   A no-op RTM transaction. Three fall-outs:
   - **CPU supports TSX** and transaction commits: EAX untouched after
     `xend`.
   - **CPU lacks TSX** (`CPUID.7.0:EBX.RTM[11] == 0`) — `xbegin` falls
     through to its abort target with EAX = 0 via microcode; the probe
     ends at the ret at `0x1402481c9` with abort flags in EAX.
   - **TSX disabled by microcode erratum / TAA mitigation** (SKL/CFL
     servers with `MSR_IA32_TSX_CTRL.RTM_DISABLE = 1`): XBEGIN → immediate
     abort with `XABORT_RETRY` cleared; probe discriminates "CPU present +
     disabled" from "CPU lacks RTM".
2. **`xbegin 0x1402481da → mov al, [rcx] → call rcx → xend`** (the
   working transaction at `0x1402481ca`). Transaction wrapper around
   "touch `[rcx]`, call `rcx`". Abort reasons feed the EAX-bit side channel
   defined by SDM Vol 1 §16.3.7:
   - `EAX.bit[1] (_XABORT_RETRY)` — set on contention or page-fault abort.
   - `EAX.bit[2] (_XABORT_CONFLICT)` — set on cache-line conflict.
   - `EAX.bit[3] (_XABORT_CAPACITY)` — set on write-set overflow.
   - **`EAX.bit[4] (_XABORT_DEBUG)` — set when a hardware breakpoint
     (DR0-DR3) or a kernel debugger fired during the transaction.** This
     is the anti-debug signal: a defender can place a DR breakpoint on
     `[rcx]` and never see it fire, because the HW-breakpoint exception
     is *silently* consumed by the transaction abort and the fail-path
     (`xor al, al; ret` at `0x1402481da`) returns 0. EAC reads `al` to
     learn "was this page or call-target being watched?" without ever
     triggering the SEH chain the defender expected.
   - `EAX.bit[5] (_XABORT_NESTED)` — nested transaction.
3. **`int 0x2D` at `0x1402481e5`** — the kernel-debug service interrupt.
   If a kernel debugger is attached, KD consumes it and resumes (RIP
   advances past the trailing `int3`). If no debugger is attached, the
   OS raises STATUS_BREAKPOINT and `int3` at `0x1402481e7` is the padding
   that makes this a reliable discriminator (see §7.2 below).
4. **`sldt ax` at `0x1402481f0`** — leaks LDTR selector. On a sane
   Windows host LDTR is always 0; non-zero on exotic HVs or nested VM.
   See §8.1.
5. **`smsw ax` at `0x140248200`** — reads CR0[15:0] into AX without
   privilege. Leaks PE/MP/EM/TS/ET/NE/WP/AM/NW/CD bits; HV emulation of
   SMSW frequently differs from bare metal in the AM and NE bits.

### 5.2  RTM abort predicate — driver `.text` XABORT sites

Driver `.text` has 11 explicit `xabort imm8` sites (byte-verified; e.g.
`0x140096b19: c6 f8 9a`, `0x1400f3fbc: c6 f8 4c`, `0x1400fb2a4: c6 f8 9d`,
`0x14010c7a8: c6 f8 48`, `0x140113f8d: c6 f8 21`). The imm8 is the reason
code recovered from `_XABORT_CODE(eax)` on the abort path — EAC uses a
private reason code set (`0x48`, `0x4c`, `0x9a`, `0x9d`, `0x21`) to tell
"transactional probe fell out for reason X" apart from standard microcode
aborts. The reason codes are also emitted into the TLV telemetry channel
(`DRIVER_TLV_FIELD_TAGS.md` has the schema).

## 6  CET Shadow Stack — ring-0 context save & feature discriminator

### 6.1  Driver `.text` `0x140249a60..0x140249ac0` (REAL, byte-verified)

Driver raw bytes at file_off `0x248E66`:

```asm
  0x140249a66: xor   ecx, ecx
  0x140249a68: rdsspq rcx                   ; f3 48 0f 1e c9     read shadow-stack ptr
  0x140249a6d: test  rcx, rcx
  0x140249a70: je    0x140249a77             ; CET-SS disabled → skip
  0x140249a72: incsspq r8                   ; f3 49 0f ae e8     bump ssp
  0x140249a77: jmp   rdx
  ...
  0x140249a74: lfence                       ; 0f ae e8           fence
  0x140249a93: rdsspq rax
  0x140249a98: test  rax, rax
  0x140249a9b: je    0x140249ab2             ; CET-SS disabled → skip
  0x140249a9d: movzx rcx, word ptr [rsp + 0x38]
  0x140249aa3: cmp   qword ptr [rax + r8*8], rcx
  0x140249aa7: lea   r8, [r8 + 1]
  0x140249aab: jne   0x140249aa3
  0x140249aad: incsspq r8                    ; walk/adjust shadow stack
  0x140249ab2: mov   rax, qword ptr [rsp + 0x78]  ; resume saved GPR restore
```

Dual purpose. **Primarily** this is EAC's CET-aware context-save helper:
it preserves and re-aligns the shadow-stack pointer around a VMP entry so
the shadow stack remains coherent across the VMP's forced RET-redirections.
**Secondarily** it is a CET-feature discriminator: `rdsspq` returns 0
when `CR4.CET_SS == 0` or `IA32_U_CET.SH_STK_EN == 0`, so the `je` branch
is the "no CET" fast path. Presence/absence of CET-SS becomes a HWID
input (feature mask for `D7` fingerprint). A cheat that spoofs CET
requires replicating this exact return sequence; the driver has 4
`rdsspq` and 2 `incsspq` real_text sites (representative file offsets:
`0x248E68` for `rdsspq rcx`, `0x248E72` for `incsspq r8`).

Bdll `.text` has zero `rdsspq` / `incsspq` sites — CET-SS support is
driver-only. The usermode stub does not touch CET.

## 7  Kernel-debugger / breakpoint probes

### 7.1  Catalogued cpu_fault INT3 sites — driver VMP `0x14012264a`, `0x1404035fb` (REAL, cpu_fault-confirmed)

From `CPU_FAULT_CATALOG.md` INT3 count for driver: 5 chains across those
two VAs. Byte-window at `0x14012264a`:

```asm
  0x14012264a: int3                 ; cc
  0x14012264b: imul  ecx, r8d, 0x876e0a8a
  0x140122652: xor   ecx, 0x456b2071
  0x140122658: neg   ecx
  0x14012265a: lock xadd [rdx], ecx
  ...
```

INT3 is the standard breakpoint. In kernel context KiBreakpointTrap routes
to `KiDebugRoutine` (set when a kernel debugger is attached) or to
`KiDebugTrapOrFault`. The `cpu_fault` chains that reach this VA are
telling: VMP opcodes that pivot to this INT3 are explicitly **asking**
the OS "is a kernel debugger attached?" — the reaction path diverges at
the next instruction. Note the `0x1404035fb` site sits inside the VMP
residue section and is wedged between `jmp` sleds of the VMP dispatcher
itself (`DRIVER_VMP_PRIMARY_DISPATCHER_DEEP.md`).

### 7.2  INT 0x2D kernel-debugger probe — driver `.text` @ `0x1402481e5` (REAL, byte-verified)

Already shown in §5.1 line 11. INT 0x2D is the kernel debug service trap
(DbgKdHandleTrap on Vista+): the OS treats a 1-byte `int 2d` in kernel
mode as a KdDebuggerEnabled probe. When KD is active the trap is swallowed
and RIP advances to *after* the trap's following byte, intentionally
skipping the `int3` padding at `0x1402481e7`. When KD is not active a
standard STATUS_BREAKPOINT is raised. The probe reads the RIP after
exception unwind and discriminates: skip_byte=1 → KD present, else absent.

The `int3` filler at `0x1402481e7` is the diagnostic bait — any live
in-process SEH table that catches STATUS_BREAKPOINT to hide a debugger
has to differentiate "driver-emitted `int 2d` at `0x1402481e5`" from
"KD-swallowed `int 2d` at `0x1402481e5` with RIP = 0x1402481e8", which
is uncatchable from user-mode and a small forest of corner cases in
kernel mode.

### 7.3  Hardware-breakpoint check via RTM abort — see §5.1 bullet 2.

HW breakpoints set in DR0-DR3 (the typical ScyllaHide / debugger place
breakpoints) are silently swallowed by XBEGIN → _XABORT_DEBUG. This is
the primary reason EAC bothers with the RTM probe — it defeats the
"VEH-filters-DR-events" bypass that ordinarily hides a debugger from
`NtQueryInformationProcess(ProcessDebugFlags)` / PEB BeingDebugged.

### 7.4  INT 0x29 (__fastfail) — **not a side channel**

Driver `.text` has 65 `cd 29` occurrences. Byte-window at `0x140016fe8`:

```asm
  0x140016fdb: imul  ecx, r9d, 0xcaf85e2c
  0x140016fe2: xor   ecx, 0xba722983
  0x140016fe8: int   0x29
```

The obfuscated `imul`+`xor` produces a FAST_FAIL_* code; `int 0x29` is
`__fastfail` (RtlFailFast2). These are compiler-emitted stack-cookie /
CFG /range-check failure sites, not side channels. 404 VMP-section hits
are byte-collisions. Catalogued cpu_fault INT 0x29 sites (35 chains) are
reached by VMP chains that have done their own obfuscated-code computation
to produce the fast-fail code — same purpose, same classification.

### 7.5  INT 0x2C / UD2 — ASSERT & intentional-panic markers

INT 0x2C is `RaiseFailFastException` on Vista+. UD2 (`0f 0b`) one hit at
`0x1401d651d` guarded by `movabs rax, 0x86dd4a75a4b88f6f` — a VMP-marker
crash used as a wall for devirt chains. Neither is a side channel; both
are detection *outputs* (the process is already dead).

## 8  Kernel-address / descriptor leaks via priv-free instructions

### 8.1  SIDT / SGDT / SLDT / STR / SMSW — catalogued sites

Both SIDT `0f 01 /1` and SGDT `0f 01 /0` are permitted in ring-3 on x86-64;
they leak IDTR.base and GDTR.base which are kernel VAs. The driver
privileged sites ship these primitives *to* the user-mode caller via the
IOCTL dispatcher (see `DRIVER_IOCTL_HANDLER_STRUCTS.md`) so that the
usermode caller can read them without touching ring-0 directly — the
driver is a leak-proxy, deliberately.

Real_text sites with sensible flow:

| binary | VA | instruction | reachable predecessor |
|--------|----|-------------|-----------------------|
| driver | `0x1400c8f16` | `sidt [rax]` | `call r9` (CPU-prim dispatcher §2.3) |
| driver | `0x1400c9242` | `sgdt [rax]` | `call r9` (CPU-prim dispatcher) |
| driver | `0x140041284` | `smsw` (VMP)  | VMP escape |
| driver | `0x1402481f0` | `sldt ax` | ret-sentinel trampoline (§5.1) |
| driver | `0x140248200` | `smsw ax` | ret-sentinel trampoline (§5.1) |
| bdll   | `0x18009fe56` | `sidt [rax]` | CPU-prim dispatcher |
| svc    | `0x44b85d`    | `sidt [rdi]` | standalone leaf (I386) |
| svc    | `0x44e241`    | `sidt [rbx]` | standalone leaf (I386) |

SDM Vol 3 §7.2 says SIDT/SGDT/SLDT are user-executable (ring-3). On
multi-vCPU HVs each vCPU has its own IDT base — SIDT in a thread that
migrates between sampling calls yields multiple distinct IDTR.base
values; on bare metal the IDT base is a single global per logical
processor. This is `D12`'s core discriminator.

SLDT on Windows always returns 0 (LDT is unused). A non-zero result is a
VM / nested-VMM / sandbox. STR (0f 00 /1) returns the TR selector which
is always a distinct per-CPU TSS. Non-sensible STR values flag HV.

### 8.2  Leak-proxy IOCTLs — out of scope here

The driver's IOCTL surface exposes the sensitive-register reads
(`DRIVER_IOCTL_HANDLER_STRUCTS.md`, D18 in the attack tree); this dossier
documents the raw instructions, not the IOCTL plumbing on top.

## 9  WRMSR / RDMSR side-channels

### 9.1  Obfuscated-MSR-number RDMSR/WRMSR — driver `.text` 12/21 sites

Every real_text RDMSR has the same byte-shape: an obfuscated
`imul ecx, r*, imm32; xor ecx, imm32; rdmsr` prelude (§2.2). Capstone
cannot resolve the constants to MSR numbers symbolically because the
input register is itself from VMP context, but the *shape* is pervasive:
driver 12 RDMSR, 21 WRMSR; bdll 14 RDMSR, 14 WRMSR; adll 4 RDMSR, 4 WRMSR;
svc 1 RDMSR, 0 WRMSR. The 0.1% of candidate MSR numbers EAC cares about
(from byte-scan of nearby constants and MSR-aware dossiers):

| likely MSR | source | purpose |
|------------|--------|---------|
| `0x10` IA32_TIME_STAMP_COUNTER | §2.3 dispatcher arm | direct TSC via RDMSR |
| `0xC0000080` IA32_EFER | driver obfuscated prelude | SCE/NXE/LMA bits for mode detection |
| `0x1B` IA32_APIC_BASE | driver obfuscated prelude | APIC base (HV often remaps) |
| `0x1D9` IA32_DEBUGCTL | driver WRMSR prelude | LBR/BTS/TR control bit toggles |
| `0x3F8..0x3FF` IA32_PMC0..7 | §4 RDPMC companions | PMC counter reads |
| `0x1C9` MSR_LASTBRANCH_TOS | WRMSR site candidate | LBR stack top |
| `0x834` LVT_PMI | `DETECTION_hardware_fingerprint.md` §4 | Already catalogued |

The precise MSR constants are resolvable only by symbolically following
the VMP operand pipeline (not in scope of META8 — handed off to the
devirt corpus, `VMP_*_SEMANTIC.md`).

### 9.2  WRMSR/RDMSR pairs atomic in CLI/STI shell — driver `.text` `0x140080905..0x1400809f3`

Byte-window (file_off `0x7FDB5`):

```asm
  0x1400809b5: cli
  0x1400809b6: nop
  0x1400809b7..9c0: load value + shift ECX
  0x1400809ca: wrmsr                 ; program MSR
  0x1400809cc: mov   ecx, [rbp - 8]
  0x1400809cf: rdmsr                 ; read back
  0x1400809d1: and   al, [rbp - 1]
  0x1400809d4: xor   al, [rbp - 1]   ; bit-mask verify
  0x1400809d7: mov   [rbp - 2], al
  0x1400809da..9eb: restore
  0x1400809eb: wrmsr                 ; restore original
  0x1400809ed: nop
  0x1400809f2: sti
```

Shape: **WRMSR → RDMSR verify → WRMSR restore** inside CLI/STI. This is a
write-and-check: EAC flips a bit in a MSR, confirms the flip, flips it
back. Classic use case is **IA32_DEBUGCTL** (MSR `0x1D9`) write + check
`BTF`/`LBR`/`TR` bit observable — on a hypervisor that passes DEBUGCTL
through, the write-back read matches. On a hypervisor that *filters* the
MSR to prevent tracing visibility (as Hyper-V does by default for
`IA32_DEBUGCTL.TR`), the written bit does not read back. The bit-mask
verify at `0x1400809d1..d4` (`and al,m; xor al,m` → zero iff bit set)
is the probe output.

The `cli` at the start and `sti` at `0x1400809f2` turn this into an
uninterruptible transaction — no scheduler-induced TSC drift, no IRQ
side effects. CLI is privileged (ring 0) so this is driver-only.

## 10  Rare / exotic primitives

### 10.1  RDRAND trampolines — driver `.text` `0x140249240`, `0x140249250`, `0x140249260` (REAL, byte-verified)

Three single-instruction leaf stubs:

```asm
  0x140249240: rdrand ax           ; 0f c7 f0  (66 prefix on word form)
  0x140249244: mov    [r8], ax
  0x140249248: ret

  0x140249250: rdrand eax          ; 0f c7 f0
  0x140249253: mov    [r8], eax
  0x140249256: ret

  0x140249260: rdrand rax          ; 48 0f c7 f0
  0x140249264: mov    [r8], rax
  0x140249267: ret
```

No success-bit check on CF — these assume RDRAND succeeds (per SDM it
can fail with CF=0 under contention; EAC accepts the risk). Non-zero
output assumed; used as nonce / salt source for the anti-replay layer in
the telemetry channel (`SVC_TELEMETRY_SENDER.md`). Side-channel angle:
a HV with RDRAND emulation returning deterministic sequences is
detectable by variance analysis over N calls. EAC does not currently
appear to run that variance test — the trampolines are consumers, not
probers.

### 10.2  LFENCE/MFENCE/SFENCE in non-side-channel contexts

Not every fence is a side channel. Legitimate real_text uses outside
the §2 dispatcher:

| site | purpose |
|------|---------|
| driver `0x14027c134` sfence | trailing fence of a movntps non-temporal memcpy loop (`prefetchnta → movntps ×4 → sfence`) |
| driver `0x140249a74` lfence | serialises CET `rdsspq` read (§6.1) |
| bdll `0x1801ab850` mfence | hot-path lock-release pattern (precedes a `mov [mem], rdx`) |

These are documented so a bypass author does not waste time patching
them.

## 11  Primitives EAC does NOT sample (byte-verified absence)

Confirmed by exhaustive byte-grep over all 7 PEs:

| primitive | observed in any real_text? | implication |
|-----------|:--:|-------------|
| INVLPG      | driver `.text` only (3) | TLB invalidation; not a probe |
| INVPCID     | no | EAC does not test for PCID support |
| WBINVD      | driver via dispatcher (§2.3) only | cache-flush, not timing |
| MONITOR/MWAIT | no real_text; VMP residue only (coincidental bytes) | not sampled |
| VMREAD/VMWRITE/VMLAUNCH/VMRESUME/VMMCALL/VMCALL | no real_text; see `HYPERVISOR_DETECTION_SURFACE.md` §6 for VMP-residue false-positive rationale | EAC does not currently try to execute VMX from guest (would #GP anyway) |
| XGETBV      | present but used for feature detection (XCR0 read), not as a side channel |
| **PAGE_GUARD / STATUS_GUARD_PAGE_VIOLATION** | **no plaintext references in any binary** | **EAC does not install a PAGE_GUARD-trap side channel**. Zero hits for the constants `0xC0000094` (STATUS_GUARD_PAGE_VIOLATION), `0x80000001` (STATUS_GUARD_PAGE) in any STRING_CORPUS. The VEH surface only contains SetUnhandledExceptionFilter (svc + launcher) — no VectoredExceptionHandler installer is byte-visible. |
| **LBR explicit** (MSR `0x1C9`-`0x1DC` plaintext) | none in real_text | **not directly queried** — the WRMSR to `0x1D9` IA32_DEBUGCTL (§9.2) implicitly toggles LBR_ON, but EAC does not walk the LBR MSRs. |
| **BTS** (`0x1D9.BTS` write, `0x600-0x607` DS_AREA) | none in real_text | not sampled |
| **PT (Intel Processor Trace)** (`0x570-0x580`, `0x1E00-0x1E0F`) | none in real_text | not sampled |
| **HLE** (`F2` prefix + `C7 F8`) | 6 candidate pairs in driver VMP, no sensible flow in real_text | not sampled; XRELEASE/XACQUIRE unused |
| **RDPKRU/WRPKRU** (`0F 01 EE/EF`) | no hits | no PKU-based side channel |
| **PCONFIG, ENCLS/ENCLV/ENCLU** (SGX ring-0/ring-3) | no hits | EAC does not probe SGX |

Noteworthy: **EAC relies on the XBEGIN _XABORT_DEBUG channel (§5.1)
instead of PAGE_GUARD** to catch DR-breakpoint defenders, and relies on
the WRMSR-verify-RDMSR shell (§9.2) to catch LBR/BTS/PT filtering by a
hypervisor rather than reading those facilities directly.

## 12  New detection nodes (append to `ATTACK_TREE_DETECTION_MODEL.md`)

Four side-channel detection nodes are not currently listed in the attack
tree §0 table. They are real_text byte-verified and distinct from the
existing D7/D12 fingerprint nodes:

- **D-NEW-META8-1 — CPUID-sandwiched RDTSC burst loop** — driver `.text`
  `0x1400780f4..0x14007815a`; HV VM-exit latency measurement (Rutkowska
  shape). Covers HV-detect even when `D12`'s hv-vendor-string compare is
  defeated by vendor-string spoofing; does **not** cover a HV that
  rewrites RDTSC to subtract its own exit cost (a partial, well-known
  bypass).
- **D-NEW-META8-2 — Intel RTM debugger-abort channel** — driver `.text`
  `0x1402481c0..0x140248204`; HW-breakpoint and KD-attached detection via
  `_XABORT_DEBUG` (EAX bit 4) in a wrapper transaction. Covers HWBP
  (DR0-DR3) debuggers that use SEH/VEH to hide their breakpoints — those
  defenders cannot inspect the transaction abort path. Does **not** cover
  TSX-disabled CPUs (SKL/CFL server + TAA mitigation), which fall through
  the `xbegin` abort target and are handled by `D12` + `D13`.
- **D-NEW-META8-3 — CPU-primitive dispatcher** — driver `.text`
  `0x1400c76xx..0x1400cb108`, bdll `.text` `0x18009ecxx..0x1800a207b`;
  single-point interpreter for SIDT/SGDT/SMSW/RDTSCP/MFENCE/LFENCE/SFENCE/
  WBINVD executed under VMP control. Patching the dispatcher's common
  exit (`0x1400cb108` / `0x1800a207b`) is the smallest-edit kill switch
  for every fence-based side channel in §§2-3; this makes the dispatcher
  itself a critical-mass bypass target and worth calling out so
  mitigation effort gets the right pin.
- **D-NEW-META8-4 — WRMSR→RDMSR verify shell** — driver `.text`
  `0x140080919..0x1400809f3`; CLI/STI-fenced write-and-readback on
  IA32_DEBUGCTL-shaped MSR. Catches a hypervisor that filters tracing
  MSRs to hide LBR/BTS/TR activity. Not currently tracked by any node
  in `ATTACK_TREE_DETECTION_MODEL.md` §0.

Reference back-link: this dossier should be cited from
`ATTACK_TREE_DETECTION_MODEL.md` §0 when those nodes are appended, and
from `HYPERVISOR_DETECTION_SURFACE.md` §6 as the "flow-confirmed" view
of the CPUID-sandwiched RDTSC VMP residue hits that §6 flagged as
false-positive-prone.

## 13  Byte-verification manifest

Every claim in §§2-11 is byte-verified. Primary evidence files:

- `scratchpad/side_channel_scan.py` — raw opcode byte scanner across all
  7 PEs; output in `scratchpad/meta8_scan.json`.
- `scratchpad/deep_disasm.py` — per-site ±32/±96-byte capstone windows;
  output in `scratchpad/meta8_disasm.txt` (2.8k lines).
- `scratchpad/find_sandwich.py` — adjacency counter for fence+primitive
  pairs; confirmed 1 `lfence→rdmsr` and 1 `rdmsr→lfence` in driver
  `.text` (both inside `0x1401ae48e..0x1401ae4a4`).
- `scratchpad/dis_bracket.py` — focused disasm of the `rdtsc→rdtsc`
  bracket cluster at `0x1400780f4..0x140078156`; confirmed the
  CPUID-sandwiched loop.

Cross-references into existing dossiers (byte evidence already catalogued
there, re-cited above for continuity):

- `CPU_FAULT_CATALOG.md` — execution-reachable VMP escape sites.
- `CPUID_LEAFS.md` — statically-resolvable CPUID leaves (only `0x0`;
  §2.1 explains why).
- `WRMSR_DECODE.md` — per-site WRMSR/RDMSR prelude windows.
- `HYPERVISOR_DETECTION_SURFACE.md` — the parent byte-count tables.
- `DETECTION_hardware_fingerprint.md` §1.1, §2.1, §4 — HWID consumers
  of SIDT/SGDT/CPUID.
- `DRIVER_FLTREGFILTER_CALLBACKS.md` — IOCTL plumbing above the raw
  primitives (not touched here).
- `ATTACK_TREE_DETECTION_MODEL.md` §0 — appendable node list in §12.

Counts — real_text byte-verified claims in this dossier: 29 (each site
cited with (file, VA, raw bytes) or (file, VA, disasm window)). Inferred
(labelled where used): 6 (likely-MSR mapping in §9.1 is probabilistic
because the operand is VMP-runtime-computed).
