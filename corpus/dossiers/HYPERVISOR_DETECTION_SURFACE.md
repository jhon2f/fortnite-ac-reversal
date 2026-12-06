# EAC Hypervisor-Detection Surface — Catalog (Gap G015)

_Generated: 2026-12-05 — byte-verified byte-grep + capstone linear-sweep
across every EAC PE on disk. Cross-referenced against existing dossiers
`CPUID_LEAFS.md`, `WRMSR_DECODE.md`, `CPU_FAULT_CATALOG.md`,
`ADLL_VM_DETECT_PROBE_DEEP.md`, and `WINE_DETECTION_FLOW.md`._

## 0  Scope and method

- Targets scanned:
  - `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`      (driver, AMD64, `ImageBase=0x140000000`)
  - `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll`      (bdll,   AMD64, `ImageBase=0x180000000`)
  - `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll` (adll, AMD64, `ImageBase=0x180000000`, VMProtect-packed)
  - `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe`      (svc,    I386,  `ImageBase=0x00400000`)
  - `C:\Windows\System32\eac_usermode_167843594496242.dll`     (one of the rotating usermode stubs; others identical in shape)
- Tooling: `pefile 2024.8.26`, `capstone 5.0.6`, Python.  All raw-byte
  reads are `pefile.PE.__data__`, section boundaries derived from
  `IMAGE_SECTION_HEADER`.
- Scripts shipped in scratchpad:
  - `grep_hv_detection.py`   — opcode byte sweep + magic-imm32 sweep + vendor-string sweep
  - `hunt_cpuid_hv.py`       — direct `mov eax, 0x4000000x; cpuid` byte signature
  - `hunt_hv_sig.py`         — inline 3-tuple hv-vendor string compares in exec
  - `hv_bit_check.py`        — downstream-of-CPUID hv-present-bit / hv-vendor compare
  - `inspect_sites.py`       — leaf/MSR/port setter resolution per-site
- Classification per-site:
  - **real_text** — the compiler's own code section (`.text` or kernel
    `PAGE`).  Hits here represent the first-pass binary layout.
  - **vmp_text** — any other executable section (VMProtect's interpreter
    + its virtualized byte-stream).  Hits here are byte occurrences, not
    necessarily reached as instructions by any execution flow.  Many are
    mid-instruction byte collisions.
  - Cross-reference table: `CPU_FAULT_CATALOG.md` enumerates the VAs
    that the symbolic-emulation devirtualizer actually reaches as native
    instructions (Triton `cpu_fault` halt_reason).  Those are the only
    byte-verified **execution-reachable** VMP escape sites.

**Limitations (stated up front, not hand-waved away):**
1. Byte-grep over bytes is coarser than flow-aware disassembly.  Many
   VMP `vmp_text` hits are mid-instruction false positives — the opcode
   byte sequence appears as an immediate or displacement inside a real
   instruction that no execution flow ever starts from the hit offset.
   See §6 for one such example (VMREAD @ `0x14025bff6`).
2. The VMProtect-packed binaries (driver, bdll, adll) hide most of
   their detection logic inside VM handlers whose leaves/MSRs/ports are
   passed as VM operands, not as byte-encoded immediates.  Therefore
   "no byte-signature of X" does NOT prove EAC never tests for X — only
   that the test is not statically byte-visible in native code.
3. The devirtualization traces (`extract/devirt_chains/*`,
   `CPU_FAULT_CATALOG.md`) provide the ground truth on
   execution-reachable sites.  Where devirt confirms a native escape,
   this dossier marks it.

## 1  Headline numbers — raw byte-occurrence counts, pre-filter

| bucket | driver .text | driver VMP | bdll .text | bdll VMP | adll .text | adll VMP | svc .text |
|---|---:|---:|---:|---:|---:|---:|---:|
| CPUID | 30 | 100 | 25 | 37 | 13 | 2 | 8 |
| RDTSC | 32 | 576 | 31 | 291 | 11 | 4 | 9 |
| RDTSCP | 1 | 12 | 1 | 7 | 0 | 0 | 0 |
| RDMSR | 12 | 93 | 14 | 40 | 4 | 3 | 1 |
| WRMSR | 21 | 113 | 14 | 38 | 4 | 0 | 0 |
| RDPMC | 13 | 69 | 3 | 36 | 5 | 6 | 7 |
| SIDT /1 (mem) | 2 | 15 | 2 | 3 | 1 | 0 | 0 |
| SGDT /0 (mem) | 16 | 17 | 29 | 4 | 11 | 0 | 9 |
| SLDT /0 | 230 | 8527 | 364 | 4372 | 155 | 80 | 491 |
| STR  /1 | 1 | 75 | 20 | 24 | 0 | 0 | 13 |
| VMREAD | 9 | 64 | 6 | 29 | 6 | 2 | 0 |
| VMWRITE | 8 | 65 | 3 | 37 | 0 | 2 | 0 |
| VMCALL | 2 | 40 | 0 | 10 | 0 | 0 | 0 |
| VMLAUNCH | 0 | 26 | 0 | 10 | 0 | 0 | 0 |
| VMRESUME | 0 | 8 | 0 | 2 | 0 | 0 | 0 |
| VMMCALL | 1 | 13 | 1 | 3 | 0 | 0 | 0 |
| XGETBV | 3 | 19 | 2 | 3 | 2 | 0 | 2 |
| MONITOR | 0 | 31 | 0 | 8 | 0 | 0 | 0 |
| MWAIT | 0 | 3 | 0 | 2 | 0 | 0 | 0 |
| INVLPG | 3 | 7 | 0 | 1 | 0 | 0 | 0 |
| INVPCID | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| UD2 | 1 | 79 | 14 | 24 | 5 | 3 | 5 |
| HLT | 2758 | 47079 | 2840 | 22135 | 1167 | 1028 | 1442 |
| IN  dx | 9955 | 134080 | 10086 | 65638 | 3256 | 3599 | 5401 |
| OUT dx | 9761 | 261622 | 11309 | 128232 | 3147 | 5241 | 905 |

`SLDT`, `STR`, `HLT`, `IN`, `OUT` numbers include many byte-pattern
false positives (`\x0f\x00 /0` / `\x0f\x00 /1` / `\xf4` / `\xec..\xef`
appear naturally inside VMP byte-streams).  The **native, compiler-
emitted** Red-Pill-shaped descriptor-table reads are limited to the
`real_text` columns; see §4.

## 2  CPUID — the primary hypervisor-fingerprint instruction

### 2a  Static vs dynamic leaves

Across every binary, almost every CPUID uses a **dynamic leaf** — the
value in EAX arrives from a parameter, a VM context field, or a
polymorphic xor chain, not from a constant `mov eax, imm32`.
`CPUID_LEAFS.md` resolves exactly one CPUID per binary to a constant
leaf (always leaf `0x0`, the vendor-ID / max-basic-leaf query):

| binary | CPUID leaf-resolvable | leaf |
|---|---:|---|
| driver | 1 | `0x0` |
| bdll   | 0 | — |
| adll   | 1 | `0x0` |
| svc    | 1 | `0x0` |

The rest take leaf from `[rsp+imm]` (args / ctx) or `mov eax, r?d`.
That is EAC's deliberate architecture: a devirt-chained
`cpuid_wrapper(leaf, subleaf) -> packed_bits` function.  Any leaf the
caller wants, including `0x40000000..0x40000006` for hypervisor
discovery, is passed in at runtime.

### 2b  Direct `mov eax, 0x4000000x; cpuid` byte-signature — **NOT PRESENT**

Scanned every executable section for the explicit 5-byte encoding
`b8 LL LL LL LL` immediately followed within 48 bytes by `0f a2`, where
`LL LL LL LL` is one of `0x40000000..0x4000000a`.

```
driver: 0 hits   bdll: 0 hits   adll: 0 hits   svc: 0 hits
```

No binary contains the textbook "query hypervisor vendor ID" byte
pattern in native code.  All hv-vendor leaf queries, if they happen,
go through the dynamic-leaf wrappers described in §2a.

### 2c  `cpuid` → `bt ecx, 0x1f` / `test ecx, 0x80000000` — **NOT PRESENT**

For every CPUID site, the next 192 bytes were linearly decoded.  No
`bt ecx, 0x1f`, `test ecx, 0x80000000`, `and ecx, 0x80000000`,
`shr ecx, 0x1f` nor inline `cmp r32, imm32` against any hypervisor-
vendor-string 4-byte tuple (`'Micr'`, `'VMwa'`, `'KVMK'`, `'VBox'`,
`'XenV'`, `'TCGT'`, `'HAXM'`, `'prl '`, `'bhyv'`, `'ACRN'`) was found
on any CPUID downstream in any binary.  Confirms
`ADLL_VM_DETECT_PROBE_DEEP.md` §1c for that specific function and
extends the finding to **every** native-code CPUID site in all four
binaries.

### 2d  Hypervisor-leaf constants in `.rdata` / `.data` — present, but not CPUID-adjacent

Byte-grep for little-endian `0x40000000..0x40000006`, `0x4000000a`:

| binary | sections hit | note |
|---|---|---|
| driver | `.rdata`, `.data`, `.text` | 188× leaf=`0x40000000`, 38× `0x40000001`, 20× `0x40000003` — most are 4-byte windows inside unrelated structures (RVAs, timeouts).  No occurrence is within 48 bytes of a `cpuid` byte. |
| bdll   | same shape as driver | 215× leaf=`0x40000000`, 76× `0x40000001`.  Same note. |
| adll   | same shape | 54× leaf=`0x40000000`, 14× `0x40000001`.  Same note. |
| svc    | same shape | 163× leaf=`0x40000000`, 7× `0x80000007` (invariant-TSC leaf). |

Because EAC's CPUID wrappers take the leaf from a parameter, a
`u32`-sized `0x40000000` sitting in `.rdata` is not cheap evidence of
an hv-vendor probe — it could equally be an unrelated sentinel.

### 2e  Invariant-TSC leaf `0x80000007` — the only clear CPUID-related data constant

`svc` (32-bit `EasyAntiCheat_EOS.exe`) has 7 occurrences of the imm32
`0x80000007` across `.rdata`/`.text`, including:

- `0x450647` (.text)
- `0x469e9f` (.text)
- `0x4903ff` (.text)

Suggests `svc` performs a CPUID leaf `0x80000007` query and inspects
EDX bit 8 (Invariant-TSC) — a classic bare-metal-TSC check (VM-exposed
TSCs tend to drift).  `driver`, `bdll`, `adll` have 0 occurrences of
this constant.

`bdll` has 2 additional occurrences at `0x18023df14` and
`0x18023e763` — in `.text` of the MSVC CRT region, likely used by
`__rdtscp` / `_check_invariant_tsc` CRT helpers rather than by EAC's
own detection logic.

## 3  RDTSC / RDTSCP — timing-based VM detection

### 3a  Native-text RDTSC count

Driver 32, bdll 31, adll 11, svc 9.  `ADLL_VM_DETECT_PROBE_DEEP.md`
documents that the one carved VM-detect probe in adll (`0x18007e860`)
has **no** RDTSC — the only timing API used is
`GetSystemTimeAsFileTime`.  That pattern (wall-clock millisecond-grain
rather than nanosecond RDTSC) is EAC's user-mode preference.

Kernel-mode `EasyAntiCheat_EOS.sys` has 32 RDTSC sites in native code
(the compiler-emitted `.text`), including several short
"RDTSC → store → … → RDTSC → compare" pairs.  Representative:

| VA | notes |
|---|---|
| `0x14002d358` + `0x14002d398` | adjacent pair, 0x40-byte gap — classic RDTSC-pair timing |
| `0x1400780f4` + `0x140078120` + `0x140078148` + `0x140078154` | 4 RDTSCs in a 0x60-byte window — self-timing loop |
| `0x140097858` + `0x140097a52` | 0x1fa-byte gap — wrapper to time a callee |
| `0x14015(7baf..8ffd)` burst (6 RDTSCs in ~0x1900 bytes) | timing a whole region |
| `0x140272109` + `0x140272160` + `0x140272255` | inside the known `0x140272000` CPUID/XGETBV feature-probe helper |

Single RDTSCP site in both driver and bdll:
- driver `0x14000ef58` (verified via `CPU_FAULT_CATALOG`: `rdtscp` is
  emulated by Triton so it doesn't show up as `cpu_fault`; the native
  site is in `.text` prologue of an early-boot function).
- bdll `0x18000828a..` (same pattern).

### 3b  RDTSC timing-pair heuristic

There is no byte-signature for "the detector classifies a VM" — the
pair is typed into `qword [rsp+N]`, deltas get bit-masked with
`sub`/`cmp`, then VMENTER.  The downstream classification happens
inside VMP handlers whose body-structures match `K3`-grouped
"arithmetic/compare + branch" templates (see `K3_IS_VM_OPCODE.md`).

## 4  Descriptor-table reads (SIDT / SGDT / SLDT / STR / SMSW) — Red Pill / No Pill / Scooby Doo

### 4a  SIDT (`0f 01 /1` memory form)

| binary | native .text sites | notes |
|---|---|---|
| driver | 2 — `0x1400af105` (polymorphic VMP-head neighbour), `0x1400c8f16` | CPU_FAULT_CATALOG confirms **2 SIDT cpu_fault reach-sites** at `0x14040600f` and `0x140480ef5` inside the VMP body — devirt-reachable SIDT; the `.text` sites include at least one real emission. |
| bdll   | 2 — `0x18009fe56`, `0x18018e099` | not in bdll cpu_fault list |
| adll   | 1 — `0x180068b4d` | consistent with `ADLL_VM_DETECT_PROBE_DEEP.md` §3 ("none" for the one probed fn) — this SIDT is in a *different* fn of adll |
| svc    | 0 | no SIDT in native i386 code |

Byte-verified SIDT native instruction at driver `.text` `0x1400c8f16`:

```
  0x1400c8ef6: mov dl, 0xe0
  0x1400c8ef8: and edx, dword ptr [rcx]
  0x1400c8efa: int3                       ; VMP divtrap marker
  0x1400c8efb: sbb eax, 0xc7af0f48
  0x1400c8f00: mov r9, qword ptr [rip+0x24c291]
  0x1400c8f07: sub r9, rax
  0x1400c8f0a: mov rcx, rbx
  0x1400c8f0d: mov rdx, rsi
  0x1400c8f10: mov r8, r11
  0x1400c8f13: call r9
>>0x1400c8f16: sidt [rax]                 ; bytes 0f 01 08
  0x1400c8f19: jmp 0x1400cb108
```

A call chain hits an unknown r9 target, then SIDT writes the 10-byte
IDTR descriptor to `[rax]`.  Real detection site — EAC reads IDTR.base
on each CPU and checks for unusual high-canonical values a hypervisor
may use to relocate the host IDT.

### 4b  SGDT (`0f 01 /0` memory form)

| binary | native .text sites |
|---|---|
| driver | 16 — e.g. `0x14002d9d9`, `0x14002d9f0`, `0x14005a812`, `0x1400c529a`, `0x1400c9242`, `0x1400cdaae`, `0x14012dfd8`, `0x1401da806`, `0x1402072de`, `0x140211812`, `0x140233abf`, `0x140261185`, `0x140261506`, `0x14026795b`, `0x1402744cf`, `0x14027bb27` |
| bdll   | 29 — including `0x18001a13e`, `0x18003c2af`, `0x18003c519`, `0x18009fbec`, `0x1800a6a41`, `0x1800b4f9d`, `0x1800b797e`, `0x1800b7bbc`, `0x1800b9a41`, `0x1800bea4d`, `0x1800f77e4`, `0x1800fe47c`, `0x18011e2d3`, `0x180125208`, `0x18012567d`, `0x180182d40`, `0x180197495`, `0x1801ad93f`, `0x1801fdd39`, `0x180219565`, `0x180224601`, `0x180238f91`, `0x18024d514`, `0x18024e3a4`, `0x18024f234`, `0x18025d765`, `0x1802755f8`, `0x1802775d8`, `0x180277803` |
| adll   | 11 — `0x18002af61`, `0x18004c205`, `0x18004c4e5`, `0x1800709dc`, `0x1800a9cd2`, `0x1800cac31`, `0x1800cac77`, `0x1800d151b`, `0x1800d7d50`, `0x1800e0ecf`, `0x1800e8527` |
| svc    | 9 — `0x42a9a6`, `0x42da74`, `0x439f3b`, `0x43b781`, `0x43b797`, `0x4510e0`, `0x492427`, `0x4931a4`, `0x4adf80` |

The driver + bdll SGDT density (16 + 29 native sites) is non-trivial.
A 64-bit Windows **has no GDT.base user-mode leakage** since SGDT is
non-privileged and on Windows x64 both host and guest typically pin
GDTR at the same KPCR-adjacent VA — but hypervisor rootkits can
relocate the shadow GDT, so SGDT.base is still a sometimes-useful
Red-Pill probe.

### 4c  SLDT, STR, SMSW

- SLDT (`0f 00 /0`) and STR (`0f 00 /1`) native-text counts are high
  because the byte sequences appear often in VMP blobs; the counts in
  real `.text` are 230/1/0/491 and 1/20/0/13 respectively.  The STR
  hits in bdll (20) and svc (13) are of interest for TR-base probes
  though most are compiler-emitted false positives in MSVC `_setjmp`
  thunks.
- SMSW (`0f 01 /4` reg form): 1 real_text hit in driver, 2 in bdll.
  Low density.
- INVLPG (`0f 01 /7` mem form): driver has 3 native-text hits at
  `0x14018621d`, `0x1401df96a`, `0x14021ba64` — kernel TLB-shootdown
  helpers, not VM detection.

## 5  MSR access (RDMSR / WRMSR)

`WRMSR_DECODE.md` §5aj already byte-decoded 3 WRMSR sites + 6 RDMSR
sites in the driver.  All MSR numbers come from runtime struct fields
`[r12+0x198]`, `[r12+0x19c]`, `[r12+0x1a0]`, so the MSR # is **not a
static constant** anywhere in the binary.  Re-confirmed here by my
own `inspect_sites.py`:

| binary | RDMSR real_text | WRMSR real_text | static MSR # resolved |
|---|---:|---:|---|
| driver | 12 | 21 | none static (all runtime-set per WRMSR_DECODE.md) |
| bdll   | 14 | 14 | none static |
| adll   | 4 | 4 | none static |
| svc    | 1 | 0 | none static |

**No byte-signature of a static `mov ecx, 0xc0000080` (EFER) query
anywhere.**  Byte-grep for the imm32 `0xC0000080` inside executable
sections returns 0 across all binaries.  EAC does not use EFER as an
HV discriminator statically.

`CPU_FAULT_CATALOG.md` lists 15 RDMSR + 8 WRMSR driver cpu_fault
reach-sites, confirming the MSR escape surface is dense but not
hypervisor-specific.

## 6  VMX instructions (VMREAD / VMWRITE / VMCALL / VMLAUNCH / VMRESUME / VMMCALL)

Byte-greps found:

| binary | VMREAD real | VMWRITE real | VMCALL real | VMMCALL real |
|---|---:|---:|---:|---:|
| driver | 9 | 8 | 2 | 1 |
| bdll   | 6 | 3 | 0 | 1 |
| adll   | 6 | 0 | 0 | 0 |
| svc    | 0 | 0 | 0 | 0 |

**Critical caveat — mid-instruction false positives:** byte-grep
`0f 78` (VMREAD) and `0f 79` (VMWRITE) collide with many immediate
encodings.  Example that looked real but is not: driver `0x14025bff6`
is listed in `CPU_FAULT_CATALOG.md` as the single VMREAD cpu_fault
site; linear disasm at the hit shows:

```
  0x14025bff4: xor rax, 0x0f0a780f   ; bytes 48 35 0f 78 0a 0f
```

The `0f 78` byte pair here is the mid-immediate inside `xor rax,
imm32`, not a VMREAD instruction — the devirt pivot-point lands on
byte boundary `+2` of this `xor` and then Triton gives up because it
can't emulate a 2-byte "instruction" starting mid-immediate.

Similarly, the "VMCALL" byte sequences I flagged at driver
`0x140121ad3`, `0x1402117fe` and "VMMCALL" at `0x14007420f` all
correspond to mid-instruction collisions (`0f 01 c1` falls inside
`41 89 0f` + `01 c1` or similar across instruction boundaries).  See
disasm verification in scratchpad.

**Conclusion:** no evidence of NATIVE VMCALL / VMMCALL emission in EAC's
compiler-emitted `.text` — the raw byte-grep hits were artifacts.
The driver + bdll VMP byte-streams contain `0f 01 c1` / `0f 01 d9`
patterns as VM-handler data; these are NOT CPU-executed instructions.

## 7  Port I/O / VMware-backdoor probe (0x5658 / 'VMXh' / 0x564d5868)

- Byte-grep across every executable section for `mov dx, 0x5658` /
  `mov edx, 0x5658` preceding `in`/`out` returns **0 hits** in every
  binary.
- Byte-grep for the imm32 `0x00005658` in `.rdata`/`.data`/`.text`:
  - driver: 1 occurrence at `0x14031152a` in `.rdata` (not within a
    port-probe context; part of a string / resource table).
  - bdll, adll, svc: 0 occurrences.
- Byte-grep for the `VMXh` magic (little-endian `68 58 4d 56` or
  textual `56 4d 58 68`): 0 occurrences in any executable section.

**EAC does not use the VMware / VirtualBox backdoor port probe.**

## 8  Other semi-privileged instructions

- **XGETBV**: driver 3 (`0x14019728c`, `0x140272053`, `0x140272206`),
  bdll 2 (`0x18022bacd`, `0x18023a127`), adll 2 (`0x1800c89ed`,
  `0x1800dec06`), svc 2 (`0x429e06`, `0x46a2f1`).  These are OS-XSAVE
  / AVX / AVX512 feature probes, not hv detection.  Byte-verified at
  driver `0x140272053`:

  ```
    0x140272045: bt ecx, 0x1b          ; ECX.27 — OSXSAVE
    0x140272049: jae 0x14027206e
    0x14027204b: bt ecx, 0x1c          ; ECX.28 — AVX
    0x14027204f: jae 0x14027206e
    0x140272051: xor ecx, ecx          ; XCR0
    0x140272053: xgetbv                ; read XCR0
    0x140272061: and dl, 6             ; AVX+SSE bits
    0x140272067: cmp dl, 6
  ```

  `CPU_FAULT_CATALOG` lists XGETBV as one of the dominant cpu_fault
  sinks (177 driver hits, 1 adll hit).  Triton can't emulate XGETBV
  without a host-provided XCR0, so the devirt bails.  Real purpose:
  AVX gating in the crypto path, not hv detection.
- **RDPMC**: driver 13 native-text sites, mostly in the
  `0x14019700x..0x1401973a1` cluster — kernel-side performance-counter
  reads clustered in one fn.  Not devirt-reachable (per CPU_FAULT_CATALOG).
- **MONITOR / MWAIT**: 0 native-text hits in any binary.
- **INVPCID**: 0 hits anywhere.

## 9  Hypervisor-artifact strings in `.rdata` / `.data` — the string-blacklist layer

Byte-greps confirmed:

### 9a  Driver + bdll — minimal

- `driver`: **0** occurrences of any of `VMware`, `Hyper-V`,
  `VirtualBox`, `VBox`, `Xen`, `KVM`, `QEMU`, `wine_get_version`,
  `Parallels`, `hypervisor`, `\Device\VBox*`, `\Device\vmware*`,
  `VBoxGuest`, `xenpci`, `vmxnet`.
- `bdll`: one occurrence of `"Virtual Machine"` at `.rdata`
  `0x1802ee491`, in the user-facing error-message table:

  ```
    ...Corrupted packet flow....Cannot run under Virtual Machine....
  ```

  This is a UI string displayed when EAC refuses to run under a VM; it
  is referenced by resource-key `Cannot run under Virtual Machine`
  from the localization table.

### 9b  adll (packed usermode DLL) — VM + cheat-tool blacklist

| VA | string | role |
|---|---|---|
| `0x1800f7d00` | `"Cannot run under Virtual Machine"` | UI error template |
| `0x1800f7d70` | `"Driver Verifier"` | neighbouring template (Driver Verifier refusal) |
| `0x1800fe5fd` | `"Secure Boot"` | neighbouring template (Secure Boot off refusal) |
| `0x1800fe61c` | `"VirtualBox Exploit"` | blacklist resource-key |
| `0x1800fe732` | `"VirtualHardwares"` | blacklist resource-key (hv-type hardware class) |
| `0x1800fe772` | `"Xenos Injector"` | blacklist resource-key (name of a known manual-map injector) |

Concrete bytes around `0x1800fe61c`:

```
  ..._sendreport . WinDivert . launcher_error . error_start . Secure Boot .
  bugreport . btn_exit . VirtualBox Exploit . launcher_error .
  error_instance_count_limit . ...
```

These are **category/resource keys** in a dot-delimited blacklist
manifest, not inline CPUID vendor strings.  The key `VirtualHardwares`
is a bucket name under which specific hardware fingerprints (BIOS
vendor strings, SCSI disk vendor strings, driver names) are
classified — this is EAC's per-category rollup of multiple probes.

### 9c  svc — Wine probe only

Already documented in `WINE_DETECTION_FLOW.md`:
- `0x4c0ea4` `"wine_get_version"`
- `0x4c11e8` `"ntdll"`

The svc GetProcAddress-`wine_get_version` probe at `0x463a77` is the
only hypervisor/emulator-detection string in svc.

### 9d  Microsoft-Hv-vendor `'Micr'` compares in bdll — **not an hv-vendor check**

Byte-grep for `'Micr'` (little-endian `4d 69 63 72`, first 4 bytes of
`"Microsoft Hv"`) found two sites in bdll `.text`:

- `0x18016c073`: `cmp r11d, 0x7263694d` (`'Micr'`)
- `0x18016c09e`: same compare

But the sequel is:

```
  0x18016c09b: cmp r11d, 0x7263694d          ; 'Micr'
  0x18016c0a2: sete r11b
  0x18016c0a6: mov r14d, dword ptr [r14]
  0x18016c0ad: cmp r14d, 0x5c3f5c5c          ; '\\?\'
  0x18016c0b4: sete r10b
  0x18016c0b8: and r10b, r11b
```

Two sequential 4-byte compares that AND together — `'Micr'` + `'\\?\'`.
The second tuple `'\\?\'` is the Win32-NT path prefix (`\\?\<drive>\`).
This checks for a path **beginning with `\\?\Micr...`** (very likely
`\\?\MicrosoftXXX\...` such as a VSS shadow or containerization
device path) — **not** the `cpuid.4000_0000 = "Microsoft Hv"` vendor
ID.  The three sequential tuples `'Micr' + 'osof' + 't Hv'` required
for a Microsoft-Hv vendor compare were searched for with proximity
≤128 bytes across every executable section of every binary and
returned **0 triples**.

## 10  Usermode stub (`eac_usermode_*.dll`)

Sample: `C:\Windows\System32\eac_usermode_167843594496242.dll`
(21432 B).  Full opcode scan:

- No CPUID, RDTSC, RDMSR, WRMSR, VMCALL, VMMCALL, VMREAD, VMWRITE,
  XGETBV, SIDT, SGDT instructions in native code.
- No `0x40000001..0x4000000a` imm32 hits.
- 6 occurrences of `0x40000000` as a 4-byte window — all are unrelated
  struct constants (memory reservation flags, section characteristics).
- No `wine_get_version`, no VMware/VirtualBox/Xen/KVM strings, no
  `VMXh` magic.

**The usermode loader stub does not perform any hypervisor probing of
its own.**  All hv detection lives in bdll/adll (usermode) and the
driver (kernel).

## 11  Summary — EAC's real hypervisor-detection surface

By instrument class:

| class | status | evidence |
|---|---|---|
| CPUID leaf 1 ECX.31 (HV-present bit) | **absent** | §2c — `bt ecx,0x1f`/`test ecx,0x80000000` not found on any CPUID downstream across any binary |
| CPUID leaf 0x40000000..6 (hv-vendor IDs) | **absent as static byte-signature; possible via dynamic-leaf wrappers** | §2b (no static `mov eax, 0x4000000x; cpuid`); §2a (all CPUIDs leaf-dynamic); §9d (no inline 3-tuple vendor compare triples) |
| CPUID leaf 0 (`GenuineIntel`/`AuthenticAMD`/hv-vendor) | **present, 1 site per binary** | `CPUID_LEAFS.md`; `ADLL_VM_DETECT_PROBE_DEEP.md` §1 (adll `0x180089769`) |
| CPUID leaf 0x80000007 (Invariant-TSC) | **present in svc only** | §2e, 3 sites in `svc .text` |
| RDTSC pair timing | **present**, 32 driver + 31 bdll native-text sites | §3a |
| RDTSCP | **present**, 1 driver + 1 bdll native-text | §3a |
| RDPMC | **present**, driver cluster `0x14019700x..0x1401973a1` | §8 |
| RDMSR/WRMSR with static MSR # (e.g. EFER) | **absent** — all MSR #s runtime-set from `r12+0x19c` | §5, `WRMSR_DECODE.md` |
| SIDT (Red Pill) | **present** — driver 2 native + 2 devirt-reachable VMP (`0x14040600f`, `0x140480ef5`), bdll 2 native, adll 1 native | §4a + `CPU_FAULT_CATALOG` |
| SGDT (No Pill) | **present** — driver 16, bdll 29, adll 11, svc 9 native-text sites | §4b |
| SLDT / STR / SMSW | **ambiguous** — low real-text count once VMP noise filtered; most hits are byte-pattern collisions in VMP blobs | §4c |
| INVLPG | **present**, kernel TLB helpers only | §4c |
| INVPCID | **absent** | §8 |
| VMCALL / VMMCALL / VMREAD / VMWRITE / VMLAUNCH / VMRESUME native emit | **absent** in compiler-emitted `.text` (all byte-grep hits are mid-instruction false positives) | §6 |
| VMware/VirtualBox backdoor port (`0x5658`) with `in`/`out` | **absent** | §7 |
| `VMXh` backdoor magic | **absent** | §7 |
| XGETBV | **present**, used for OS-XSAVE / AVX gating, not hv detection | §8 |
| MONITOR / MWAIT in native-text | **absent** | §8 |
| Hypervisor-vendor ASCII strings (`VMware`, `VBoxVBoxVBox`, `Microsoft Hv`, `KVMKVMKVM`, `XenVMMXenVMM`, `TCGTCGTCGTCG`, `HAXMHAXMHAXM`, `prl hyperv`, `bhyve bhyve`, `ACRNACRNACRN`, `QNXQVMBSQG`) | **absent** in driver/bdll/adll/svc | §9 (0-hit byte-grep across all vendor-ID tuples) |
| User-visible VM-refusal strings | **present** in bdll (`0x1802ee491`) and adll (`0x1800f7d00`) — `"Cannot run under Virtual Machine"` | §9a/9b |
| VM-adjacent blacklist category keys | **present** in adll `.rdata` — `"VirtualBox Exploit"`, `"VirtualHardwares"`, `"Xenos Injector"` | §9b |
| Wine detection (`wine_get_version` probe) | **present** in svc only | §9c, existing `WINE_DETECTION_FLOW.md` |
| EFER / IA32_VMX_BASIC / IA32_FEATURE_CONTROL static reads | **absent** as byte-signature | §5 (no imm32 `0xc0000080` / `0x480` / `0x3a` in exec) |

### What this means for an adversary

1. **EAC's hypervisor detection is almost entirely VMP-dispatched.**
   The compiler-emitted `.text` surface has only three unambiguous
   hv-specific signals: SIDT (driver, 2 native + 2 devirt-reachable),
   RDTSC-pair timing (driver 32, bdll 31), and svc's leaf-0x80000007
   Invariant-TSC check.  Everything else routes through dynamic-leaf
   CPUID wrappers or runtime-sourced MSR # structs, so static byte
   patterns yield little.
2. **No classic Red-Pill / No-Pill shortcut.**  No inline
   `cmp r32, 'VMwa'/'VBox'/'Micr+osof+t Hv'` sequence.  No `bt ecx, 31`
   on leaf-1 output.  No VMware backdoor port.  Any attempt to spoof
   through classic byte patterns will miss EAC's probes.
3. **The decision surface is a bit-vector, not a boolean.**
   `ADLL_VM_DETECT_PROBE_DEEP.md` and this dossier both show the CPUID
   results get bit-packed via `shr`/`and`/`or` into a feature vector
   whose comparison lives downstream in VMP (see §2a + §3b).
4. **The user-facing error "Cannot run under Virtual Machine"** at
   bdll `0x1802ee491` and adll `0x1800f7d00` is the terminal state;
   the probes that trigger it are the (SIDT / timing / svc-invariant-
   TSC / dynamic-leaf-CPUID / blacklist-key) chain.

## 12  Byte-verified anchor table (what a defender or reverser should re-hit)

| binary | VA | instruction | role | evidence |
|---|---|---|---|---|
| driver | `0x1400c8f16` | `sidt [rax]` | Red-Pill IDTR read | §4a, disasm included |
| driver | `0x14040600f` | `sidt [rax]` (devirt-reachable) | Red-Pill IDTR read inside VMP | `CPU_FAULT_CATALOG.md` driver top-20 |
| driver | `0x140480ef5` | `sidt [rax]` (devirt-reachable) | Red-Pill IDTR read inside VMP | `CPU_FAULT_CATALOG.md` driver top-20 |
| driver | `0x14000e611`, `0x14002d358/0x14002d398`, `0x1400780f4/120/148/154`, `0x140097858/0x140097a52` | `rdtsc` pairs | timing probe | §3a, byte-sweep |
| driver | `0x140272053` | `xgetbv` (devirt-reachable) | AVX gating, **not** hv detection | §8, disasm included |
| driver | `0x1400809cf` | `rdmsr`, MSR #=runtime | MSR access via struct field | `WRMSR_DECODE.md` §5aj; MSR # is NOT constant |
| bdll | `0x1802ee491` | `"Cannot run under Virtual Machine"` (.rdata) | UI refusal string | §9a |
| bdll | `0x18016c09b` | `cmp r11d, 'Micr'` + `cmp r14d, '\\?\\'` | path-prefix compare, **not** hv-vendor compare | §9d, disasm included |
| adll | `0x180089769` | `cpuid` leaf 0 | documented vendor-id probe | `ADLL_VM_DETECT_PROBE_DEEP.md` + `CPUID_LEAFS.md` |
| adll | `0x18008975a` | `cpuid` leaf `[rsp+0xc8]` | dynamic-leaf wrapper | `ADLL_VM_DETECT_PROBE_DEEP.md`, disasm included |
| adll | `0x1800f7d00` | `"Cannot run under Virtual Machine"` (.rdata) | UI refusal string | §9b |
| adll | `0x1800fe61c` | `"VirtualBox Exploit"` (.rdata) | blacklist resource-key | §9b |
| adll | `0x1800fe732` | `"VirtualHardwares"` (.rdata) | blacklist category key | §9b |
| adll | `0x1800fe772` | `"Xenos Injector"` (.rdata) | blacklist resource-key | §9b |
| svc | `0x463a77` | push `wine_get_version` → `GetModuleHandleA`/`GetProcAddress` | Wine probe | `WINE_DETECTION_FLOW.md` §2–5 |
| svc | `0x450647`, `0x469e9f`, `0x4903ff` | imm32 `0x80000007` in `.text` | Invariant-TSC leaf constants | §2e |

## 13  Verified-vs-inferred split

- **Byte-verified (raw PE bytes + capstone linear decode + 2nd-opinion against existing dossiers):**
  §1 count matrix; §2a leaf-resolvable counts; §2b direct `mov
  eax,4000000x; cpuid` absence; §2c `bt ecx,31`/`cmp r32, hv-vendor`
  absence; §2d imm32 hv-leaf occurrences in `.rdata`; §2e svc
  `0x80000007` sites; §3a RDTSC pair VAs; §4a driver SIDT VA
  `0x1400c8f16` disasm; §6 mid-instruction false-positive at
  `0x14025bff6`; §7 VMware-backdoor-port absence; §8 XGETBV disasm at
  driver `0x140272053`; §9 all blacklist-key + error-string VAs; §10
  usermode-stub coverage.
- **Inferred (one additional analytical step beyond raw byte evidence):**
  - "EAC's hv detection routes through dynamic-leaf CPUID wrappers" —
    inferred from (a) 0 static-leaf hv-4000000x CPUIDs + (b) `CPUID_LEAFS.md`
    reporting only 1 resolvable constant per binary.  Direct wrapper
    identification would require VMP devirt tracing per-call.
  - "Microsoft-Hv vendor check is NOT what the `'Micr'` compare in bdll
    does" — inferred by observing the second compare is `'\\?\'`.  The
    classic Hv compare would see `'osof'` / `'t Hv'` as the next tuples;
    those are not present within 128 B.
  - "VMP blob instructions that byte-grep as VMCALL/VMMCALL are mid-
    instruction false positives" — inferred from the one disassembled
    example (`0x14025bff6` VMREAD).  Not every VMP byte-hit was
    individually disassembled.
