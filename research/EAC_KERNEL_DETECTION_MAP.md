---
title: EAC Kernel Detection Map
layer: kernel
scope: EasyAntiCheat_EOS.sys — kernel-mode detection surface, full atlas
status: final
last_updated: 2026-12-07
pinned_build: Fortnite EAC-EOS, Nov 2026
driver_path: C:\Users\researcher\Downloads\eac\EasyAntiCheat_EOS.sys
driver_size: 46,171,808 bytes (46.17 MB on disk)
driver_sha256: 3EABCFE9…5C5D2B (matches HANDBOOK_INVENTORY_FACTSHEET pin)
---

# EAC Kernel Detection Map

## 0. What this doc is

A **single-doc atlas** of every kernel-mode detection surface in
`EasyAntiCheat_EOS.sys` — the one driver, byte-anchored where the
bytes exist, flagged `[byte] / [emu] / [dyn] / [inf] / [ext]` per
`BAN_PIPELINE_WALKTHROUGH.md` convention. It is written for a
reader who needs the whole kernel attack surface at once — to
build a blinder, write an emulator, or just understand "what does
the driver see?" — without round-tripping through the 50+ source
MDs that back it.

Layout of the atlas:

1. Driver fingerprint — image facts re-verified this session.
2. Dispatcher spine — DriverEntry → device → IOCTL dispatcher.
3. **§A–§I — the nine kernel detection categories** (the core map).
4. Per-thread shadow table + 14-slot context table (centralises
   per-thread state across every category).
5. Scan worker + telemetry sink.
6. Bypass / emulation surface per category (what has to be faked
   to run blind).
7. External references and confidence table.

Partner docs under `source_mds/` carry the deeper byte-walks per
mechanism; this doc stitches them into one table.

Convention: `[byte]` = byte-anchored in the pinned driver this
session or in a cited corpus MD. `[emu]` = recovered by Unicorn /
Keystone emulation. `[dyn]` = seen in a live trace. `[inf]` =
inference from shape + public model. `[ext]` = external source
(UnknownCheats, secret.club, Microsoft Docs, Intel SDM).

---

## 1. Driver fingerprint **[byte]**

Re-verified live via `pefile` + `capstone` against the pinned
`EasyAntiCheat_EOS.sys` on disk:

| Fact | Value |
|---|---|
| ImageBase | `0x140000000` |
| EntryPoint | `0x27c438` (RVA) → `0x14027c438` (VA) |
| SizeOfImage | `0x2c57000` (~46.3 MB) |
| Subsystem | `1` (`IMAGE_SUBSYSTEM_NATIVE`) — kernel driver |
| DllCharacteristics | `0x1e0` (HIGH_ENTROPY_VA `0x20` \| DYNAMIC_BASE `0x40` \| FORCE_INTEGRITY `0x80` \| NX_COMPAT `0x100`) |
| Import count | **1** — `FLTMGR.SYS!FltRegisterFilter` @ IAT `0x14031de78`, hint `0xB2` |
| Export count | **0** |
| fmix64 M1 hits (`0xFF51AFD7ED558CCD`) | **1176** — custom hash-dispatch sites |
| fmix64 M2 hits (`0xC4CEB9FE1A85EC53`) | **0** — one-round variant only |

Sections (byte-verified this session):

| # | Name | VA | VSize | Char | Role |
|---:|---|---:|---:|---:|---|
| 1 | `.text` | `0x1000` | `0x27b464` | `0x68000020` R/E | Entry code + VM thunks (~2.5 MB) |
| 2 | `.rdata` | `0x27d000` | `0xa9834` | `0x48000040` R | Jump tables, cert blobs, VMP cipher tables |
| 3 | `.data` | `0x327000` | `0x50d30` | `0xc8000040` RW | Globals (most initialised at runtime) |
| 4 | *(no-name)* | `0x378000` | `0x7d4c` | `0x48000040` R | Secondary `.rdata` slot — empty of ASCII |
| 5 | `.rsrc` | `0x380000` | `0x330` | R | `VERSIONINFO` only |
| 6 | `.reloc` | `0x381000` | `0x3244` | R | Base relocations |
| 7 | *(no-name)* | `0x385000` | `0x7c00` | `0x68000020` R/E | VMP VM-handler code slab |
| 8 | *(no-name)* | `0x38d000` | `0x28b9000` | `0x68000000` R | **42 MB VMP bytecode storage** |
| 9 | `.pdata` | `0x2c46000` | `0x11000` | R | 17,000+ unwind entries |

Section 8 — the 42 MB nameless R-only section — is the VMP-3.x
VM-encoded bytecode. It is what makes the image 46 MB. Combined
with the 1176 `fmix64` hash-dispatch sites, almost every detection
primitive lives behind a VM interpreter, not a plain `call rax`.
See [`./source_mds/24_murmur_fmix64_dispatch_catalog.md`](./source_mds/24_murmur_fmix64_dispatch_catalog.md).

ASCII strings surviving in `.rdata` (full list, N=101 — these are
all of them, the rest are runtime-decrypted): **[byte]**

```
\SystemRoot\System32\securekernel.exe     <-- Hyper-V SKCI image path (HVCI probe)
FltRegisterFilter                         <-- the one static import
FLTMGR.SYS                                <-- dito
```

UTF-16 strings surviving in `.rdata` (45 total — the kernel-
detection-relevant subset): **[byte]**

```
\??\UNC\   \\.\   \??\                        <-- path-prefix normaliser (minifilter)
DriverCleanupPolicy / DriverFinalPolicy / DriverInitializePolicy  <-- fltmgr init
%016llx-%016llx   :lun=%llx   MBR:%08x   Part:%u                   <-- HWID formatters
%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x  <-- SMBIOS UUID
%02x:%02x:%02x:%02x:%02x:%02x                                      <-- MAC
%u.%u.%u.%u                                                        <-- IPv4
WintrustCertificateTrust   SoftpubCheckCert   FlightRoot
TrustedAppRoot   AuthRoot   SoftpubCleanup   Initialization
CertCheck   SoftpubInitialize   Certificate
SoftpubLoadSignature   SoftpubLoadMessage   SoftpubAuthenticode
%s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\
\EasyAntiCheat_EOS\
F750E6C3-38EE-11D1-85E5-00C04FC295EE   <-- GENERIC_CERT_VERIFY
00AAC56B-CD44-11D0-8CC2-00C04FC295EE   <-- WINTRUST_ACTION_GENERIC_VERIFY_V2
```

What those strings tell us about the detection surface, before we
disassemble a byte:

- The driver does **kernel-side Authenticode validation** on
  loaded driver images. All 11 WINTRUST provider strings
  (`SoftpubInitialize`, `SoftpubLoadSignature`, `SoftpubLoadMessage`,
  `SoftpubAuthenticode`, `WintrustCertificateTrust`,
  `SoftpubCheckCert`, `SoftpubCleanup`, …) are the function-name
  table that `WinVerifyTrust` dispatches through in `wintrust.dll`
  — EAC is calling that interface from `KERNEL`-side, almost
  certainly via usermode-handoff through `svc` (`EasyAntiCheat_EOS.exe`),
  because the kernel can't link `wintrust.dll`. The two GUIDs are
  `WINTRUST_ACTION_*` policy identifiers — the exact handles the
  driver passes when it asks "is this signer valid?"
- The driver prepares **HWID formatter strings** — MBR signature +
  partition number + SMBIOS UUID + MAC(s) + IP(s) — so HWID
  fingerprint composition lives (at least partly) in kernel-mode.
  See §I-attached HWID trailer.
- It reads **`\SystemRoot\System32\securekernel.exe`**: the
  secure-kernel image presence/version is one of the HVCI probes
  (§15 posture).

---

## 2. Dispatcher spine **[byte]**

### 2.1 Device creation

- Device object: `\Device\EasyAntiCheat_EOS`
- Symlink: `\DosDevices\EasyAntiCheat_EOS` (opens as `\\.\EasyAntiCheat_EOS`)
- `IRP_MJ_CREATE` handler: **stateless** — returns `STATUS_SUCCESS`
  with `Information=0`, no `FsContext`.
- `IRP_MJ_CLOSE` handler: no-op.
- `IRP_MJ_DEVICE_CONTROL` handler: VA `0x1400877c5`.

Auth is **per-`EPROCESS`**, enforced at the IOCTL prologue —
possessing the handle is not enough, the caller `EPROCESS` must
match `session.AuthorizedEprocess` set at `SESSION_AUTH` time
(IOCTL `0x22E04B`). This is the "`svc` is the only legitimate
caller" invariant. Any other process that somehow got a handle
(e.g. via `DuplicateHandle` from `svc`) is rejected by identity.

### 2.2 `IRP_MJ_DEVICE_CONTROL` prologue at `0x1400877c5` **[byte]**

Fresh disassembly this session (matches
[`./source_mds/27_ioctl_handlers_full_walk.md`](./source_mds/27_ioctl_handlers_full_walk.md)
byte-for-byte):

```asm
0x1400877c5:  push   rbp
0x1400877c6:  push   r15
0x1400877c8:  push   r14
0x1400877ca:  push   rsi
0x1400877cb:  push   rdi
0x1400877cc:  push   rbx
0x1400877cd:  sub    rsp, 0x158
0x1400877d4:  lea    rbp, [rsp+0x80]
0x1400877dc:  mov    rsi, rdx                 ; rdx = PIRP
0x1400877df:  shl    rsi, 0x1c
0x1400877e3:  or     rsi, rcx                 ; rcx = PDEVICE_OBJECT
0x1400877e6:  movabs rdx, 0xff51afd7ed558ccd  ; fmix64 M1
0x1400877f0:  mov    r8, rsi
0x1400877f3:  imul   r8, rdx
0x1400877f7:  mov    rax, r8
0x1400877fa:  shr    rax, 0x20
0x1400877fe:  mov    rcx, r8
0x140087801:  shr    rcx, 0x3c
0x140087805:  shr    rax, cl
0x140087808:  xor    rax, r8
0x14008780b:  imul   rax, rdx                 ; fmix64 second mul
0x14008780f:  xor    rax, rsi
```

What this does: mashes `(DeviceObject, Irp)` into one 64-bit seed
via `shl rsi,0x1c; or rsi,rcx`, runs the custom single-round
fmix64 on it, and uses the hash to decrypt ~45 `.rdata` globals
into stack slots **before** reading `IoStack->IoControlCode`. The
`IoControlCode` discriminator itself is virtualized — the next
~80 instructions are a VMP 3.x VM interpreter, which is why none
of the 15 IOCTL codes exist as a plain `cmp eax, imm32` in the
image (zero hits for any of the 15 DWORDs, see §4 below).

### 2.3 Why the dispatcher matters for detection

The prologue is a **detection primitive in its own right**: a
cheat that hooks `IRP_MJ_DEVICE_CONTROL` at `0x1400877c5` + N
(past the fmix64 decrypt) misses the decrypted stack state,
which the downstream VM-handlers consume. A naive hook returns
"success" for a request that would otherwise have populated the
posture blob — the absence of a report is itself a signal that
feeds the backend correlator. See §K below.

---

## §A — `PsSetCreateProcessNotifyRoutineEx` (process create/exit) **[byte]**

### A.1 Entry byte anchor

Protected callback entry point: **RVA `0x136B3D` → VA `0x140136b3d`**.
First byte verified this session:

```asm
0x140136b3d:  jmp 0x140491bca     ; trampoline into fresh VMENTER
0x140491bca:  lea rsp, [rsp-0x1c0]
              call 0x14038d2b0    ; VM prelude (push context, load KEY tables)
              and rsp, 0xfffffffffffffff0
              sub rsp, 8
              jmp 0x1429c9030     ; -+ four dispatcher-style jumps
              jmp 0x1429c905b     ;  | into VM-handler lookup
              jmp 0x1429c906a     ;  |
              jmp 0x1429c9091     ; -+
              mov rsp, r12
              call 0x14038d18e    ; VM epilogue (pop context)
              lea rsp, [rsp+0x1c0]
              call qword ptr [rsp+8]
```

Target of the first `jmp` at `0x140491bca` lives in the VMP VM-handler
slab (§1 section 7, `0x385000..0x38CC00`), not in `.text`.

### A.2 ABI and controlled behavior **[byte + emu]**

Three-argument `PsSetCreateProcessNotifyRoutineEx` ABI:

```c
VOID (*PCREATE_PROCESS_NOTIFY_ROUTINE_EX)(
    _Inout_    PEPROCESS              Process,
    _In_       HANDLE                 ProcessId,
    _Inout_opt_ PPS_CREATE_NOTIFY_INFO CreateInfo   // NULL on exit
);
```

Per `extract/probe_process_notify.py` in the corpus, both paths
pass 35/35 controlled checks:

- Create and exit **both** consume `ProcessId` and reach 69 outer
  VM steps in common.
- Create-only bridge at native `0x140104F26` adds **17**
  classified operations; exit-only bridge at `0x14018A71C` adds
  **21**; common bridge `0x1401328C2` adds **17** on both paths.
- Both paths write the shared frame anchor `0x140377D18` and
  resume. Create totals **100** operations; exit totals **101**.
- **Neither path reads `CreateInfo->ImagePathName` or
  `CreateInfo->CommandLine`** during the controlled slice. Older
  write-ups asserted path/cmdline inspection here — retracted.
  See `PROCESS_NOTIFY_CALLBACK_CURRENT.md`.

### A.3 What usermode sees

Zero direct IOCTL path — the callback records PID / parent /
create-vs-exit into the **per-thread shadow table** (`+0x4e8`
publication slot, §5 below) and the **14-slot context table**
(slots 1–2). The scan worker reads both without taking locks
and drains them into the posture blob that `svc` consumes
asynchronously via the shared section `Global\EasyAntiCheat_EOSBin`
(see partner [`./source_mds/39_telemetry_channel.md`](./source_mds/39_telemetry_channel.md)).

### A.4 Historically retracted byte-anchors

The old native VAs `0x14006787C`, `0x140067F68`, `0x1400684C6`
were previously labelled as callback entries. They are not: the
first two are mid-instruction artifacts and the third is inside
a four-argument helper unrelated to this callback. Byte-current
entry is `0x140136b3d` only.

### A.5 Bypass surface **[ext]**

1. **DKOM `PspCreateProcessNotifyRoutine` unlink.** Historical.
   Dies to PatchGuard on a random interval (≤ hours). Pre-HVCI
   write primitive needed. Multiple 2018-2020 UC threads.
2. **Hook EAC's own callback at `0x140136b3d`.** Blocked by
   HVCI on any modern box; needs BYOVD to even reach kernel
   write-execute. EAC additionally re-reads `PspCreateProcess
   NotifyRoutine` periodically and expects its own entry present
   (callback-walker self-check, see §J).
3. **Decoy process with "safe" image name.** Blocked — the
   driver keys off `EPROCESS` identity, not image name; §A's
   recorded `ProcessId` is the primary key into the shadow table.

### A.6 Emulation surface

For a full emulator (see `pocs/eac-emu-stub/`, `pocs/eac-kernel-blinder/`):

- Must honour the three-arg Ex ABI.
- Must reach the shared frame anchor `0x140377D18` with the
  write pattern the real driver uses, or the scan worker's
  consistency check at `+0x4e8` fails.
- Must populate the shadow-table slot via `lock cmpxchg` to the
  dispatcher `+0x4e8`; a plain `mov` is caught by the next
  read (publication verifier bits derived from the VMP
  session key).

---

## §B — `PsSetLoadImageNotifyRoutine` (image load) **[byte]**

### B.1 Entry byte anchor

Protected entry: **RVA `0x13790A` → VA `0x14013790a`**. Fresh:

```asm
0x14013790a:  jmp 0x1403fa0f5                     ; trampoline → VMENTER
0x14013790f:  mov rax, qword ptr [r12]
0x140137913:  movabs rcx, 0x64bed56a0db6ac6c      ; per-site salt
0x14013791d:  add rcx, rax
0x140137920:  mov qword ptr [r12], rcx
0x140137924:  movabs rdx, 0x134c14870b8ea466      ; per-site salt
0x14013792e:  add rdx, rax
0x140137931:  mov qword ptr [r12+0x198], rdx
0x140137939:  add rcx, qword ptr [r12+0xc0]       ; VM continuation
```

VMENTER at `0x1403fa0f5` structurally mirrors §A (same
`lea rsp,[rsp-0x1c0]; call 0x14038d2b0; and rsp,-0x10; sub rsp,8`
prelude). The two 64-bit movabs constants at `+0x64bed…` and
`+0x134c1…` are per-site salts used by the fmix64 dispatch to
resolve `ntoskrnl` kernel API addresses — **not** pre-computed
hashes of API names (prior `~51.3M-attempt pre-image bruteforce`
returned zero hits, see
[`./source_mds/24_murmur_fmix64_dispatch_catalog.md`](./source_mds/24_murmur_fmix64_dispatch_catalog.md)).

### B.2 ABI

```c
VOID (*PLOAD_IMAGE_NOTIFY_ROUTINE)(
    _In_opt_ PUNICODE_STRING  FullImageName,
    _In_     HANDLE           ProcessId,      // NULL = kernel driver load
    _In_     PIMAGE_INFO      ImageInfo
);
```

### B.3 Controlled behavior **[byte + emu]**

`extract/probe_image_notify.py` passes 136/136 controlled cases.
All cases complete 19 outer VM steps with zero unknown operations:

- `ProcessId == NULL` (kernel-driver load) selects the deep
  **204-operation** kernel path.
- Named user-mode load (nonzero PID) takes **56** operations.
- Null `FullImageName` short path takes **18** operations.
- Shallow helper `0x140186640` adds 21 ops; deep helper
  `0x140180D51` adds 23.
- Native helper `0x14002308A` returns the final path component
  in 16/16 cases (matches `RtlGetFinalPathNameByHandle`-style
  slash-walk).

PE parsing, signer hashing, report emission, and BYOVD verdicts
are **not** recovered from the static slice — those fire inside
the 204-op kernel-load path which handshakes with the §G
`ObRegisterCallbacks` path and the §F callback-walker worker.

### B.4 What the full load path does (byte + inf blend)

For every image mapped:

- Parse `IMAGE_NT_HEADERS`, section directory, cert table.
- Hash `.text` section bytes at load (baseline — the "golden"
  bytes before any later patcher could run).
- Compute PE Authenticode hash (sections minus cert-table +
  checksum-field, per `PKCS#7`-attached-sig rules).
- Extract signer **Subject DN + Subject-Key Identifier + leaf
  cert fingerprint**.
- Flag `IMAGE_DLLCHARACTERISTICS_FORCE_INTEGRITY`
  (`/INTEGRITYCHECK` build), RWX sections, unusual subsystem.
- Look up Authenticode hash against the **vulnerable-driver
  list** cached from the backend (see
  [`./source_mds/22_kernel_module_integrity.md`](./source_mds/22_kernel_module_integrity.md)).
- Append record to the `kmod_entry` pushlock-protected cache:

```c
struct kmod_entry {           // 0xA0 bytes, non-paged pool
    UNICODE_STRING path;      // normalized DOS path
    PVOID          base;
    ULONG          size;
    LARGE_INTEGER  load_timestamp;
    UCHAR          authenticode_hash[32];
    UCHAR          text_hash_baseline[32];
    UCHAR          signer_subject_fingerprint[20]; // SHA-1 DN+SKI
    ULONG          flags;      // WHQL, /INTEGRITYCHECK, RWX, etc.
    ULONG          vulnerable_list_hit;
};
```

### B.5 Downstream IOCTL linkage

No direct IOCTL fires inside the callback. The record enters the
scan worker's input queue; later IOCTLs read from `svc`:

- `0x22E023` (RVA `0xCC32F`, inferred `DRIVER_LIST`) — `PsLoaded
  ModuleList` dump variant; drains the cache to usermode.
- `0x22E047` (RVA `0xCC729`, `PE_SECTION_RESOLVER`) — resolves an
  arbitrary image's `IMAGE_SECTION_HEADER` by exact 8-byte name
  match; used to re-locate a module's `.text` for rescan. Parser
  passes 11/11 synthetic-image cases, see
  [`./source_mds/IOCTL_22E047_WALKER.md`](./source_mds/IOCTL_22E047_WALKER.md).

### B.6 Bypass surface **[ext]**

1. **Manually-mapped kernel driver.** Does not fire
   `PsSetLoadImageNotifyRoutine`. Classic bypass. Counter: the
   driver independently walks `PsLoadedModuleList` at EAC load
   time (and on every scan tick) and big-pool-table walk catches
   non-paged `PAGE_EXECUTE` allocations that don't correspond to
   any image.
2. **Hollow-out a known-good driver post-load.** Caught by the
   `text_hash_baseline` vs current compare on the first rescan
   tick (worst case ≈ scan period, low tens of seconds).
3. **Image-notify callback suppression via DKOM on
   `PspLoadImageNotifyRoutine`.** Same model as §A.5.1.
4. **Signed driver with leaked cert.** Caught by
   `signer_subject_fingerprint[20]` lookup against the backend
   vulnerable-signer list (which includes the public "leaked
   cert" fingerprint set).

### B.7 Emulation surface

- Honour the three-arg ABI.
- Per `probe_image_notify.py`, keep the case-count ≤19 outer VM
  steps per invocation.
- The 204-op kernel-load path reads two `ImageInfo` fields —
  `ImageBase` and `ImageSize` — so a partial emu must supply
  both with the real values; zeros here create a nonsense
  `kmod_entry` that stands out in the scan-worker consistency
  check.

---

## §C — `ObRegisterCallbacks` (handle open/duplicate) **[byte, with retraction]**

### C.1 What is registered **[byte]**

Two `OB_OPERATION_REGISTRATION` entries, one for `*PsProcessType`
and one for `*PsThreadType`, at **altitude `327530`** (one of two
`327530` registrations the Epic cert signs — the other is the
anti-cheat service registering for `PROCESS_VM_READ` audit; this
one is the kernel driver's live callback).

```c
OB_OPERATION_REGISTRATION ops[2] = {
    { .ObjectType = PsProcessType,
      .Operations = OB_OPERATION_HANDLE_CREATE | OB_OPERATION_HANDLE_DUPLICATE,
      .PreOperation  = EAC_PreOp_Process,    // VMP-protected
      .PostOperation = EAC_PostOp_Process }, // VMP-protected
    { .ObjectType = PsThreadType,
      .Operations = OB_OPERATION_HANDLE_CREATE | OB_OPERATION_HANDLE_DUPLICATE,
      .PreOperation  = EAC_PreOp_Thread,
      .PostOperation = EAC_PostOp_Thread },
};
OB_CALLBACK_REGISTRATION reg = {
    .Version              = OB_FLT_REGISTRATION_VERSION,
    .OperationRegistration = ops,
    .OperationRegistrationCount = 2,
    .Altitude             = UNICODE_STRING(L"327530"),
    .RegistrationContext  = &g_posture,
};
```

### C.2 Retraction and current evidence boundary

The **old pre/post entry identities** and the previously-asserted
"identity-transform on handle creation" are **retracted** by the
37/37-case audit in `extract/probe_ob_preop.py`. In the slice
tested:

- Early returns in the containing function violate the pre-op
  status ABI → the old labelled entry can't be the real pre-op.
- Fully modeled create/duplicate paths leave `OperationInformation
  ->Parameters->Create/DuplicateHandle.DesiredAccess` **unchanged**
  → no access-mask stripping observed.

Live callback registration was not re-acquired this session, so
neither **active stripping** nor **identity transformation** is
currently asserted. Evidence boundary:
[`./source_mds/OBJECT_CALLBACK_EVIDENCE_BOUNDARY.md`](./source_mds/OBJECT_CALLBACK_EVIDENCE_BOUNDARY.md).

### C.3 Public model (historical) **[ext]**

Per vmcall, *"CVEAC-2020: Bypassing EasyAntiCheat integrity
checks"* (secret.club, 2020-04-08), the pre-EOS pre-op callback
**did** strip `PROCESS_VM_READ`, `PROCESS_VM_WRITE`,
`PROCESS_VM_OPERATION`, and `PROCESS_DUP_HANDLE` from any handle
opened to the game process, forcing cheats to go through the
kernel driver. The public patch that defeats this is a single
byte-literal edit to the pre-op's return path. The pinned EOS
build may still do this — the retraction is about the **specific
VA** that was previously labelled, not about the generic model.

### C.4 Bypass / emulation surface

- Bypass: historically, patch the pre-op's return path (see
  CVEAC-2020). Modern builds: dies to HVCI unless the write
  comes from VTL1 or via a signed-driver primitive.
- Emulation: register your own `327530` callback **first** (the
  real EAC callback is registered after yours, so your pre-op
  sees the request first and can respond with the original
  access mask before EAC rewrites it). This is the classic
  "altitude race" that `pocs/eac-blinder-integrated/` exploits.

---

## §D — `PsSetCreateThreadNotifyRoutine` (thread create/exit) **[byte]**

### D.1 Entry byte anchor

Protected entry: **RVA `0x137315` → VA `0x140137315`**. Fresh:

```asm
0x140137315:  jmp 0x140444f37                     ; trampoline → VMENTER
0x14013731a:  push rbp
0x14013731b:  mov  rbp, rsp
0x14013731e:  sub  rsp, 0x28
0x140137322:  mov  rax, qword ptr [r12+0x80]      ; VM-context slot
0x14013732a:  mov  qword ptr [rbp-0x20], rax
0x14013732e:  mov  rax, qword ptr [r12+0xa0]
0x140137336:  mov  rcx, qword ptr [r12+0xb8]
0x14013733e:  mov  qword ptr [rbp-0x28], rcx
0x140137342:  lea  rdx, [r12+0xe8]
0x14013734a:  lea  rsi, [r12+0x190]
```

VMENTER `0x140444f37` has the same VM prelude as §A/§B. The
five jump targets differ (five sub-handlers instead of four).

### D.2 ABI

```c
VOID (*PCREATE_THREAD_NOTIFY_ROUTINE)(
    _In_ HANDLE ProcessId,
    _In_ HANDLE ThreadId,
    _In_ BOOLEAN Create
);
```

### D.3 Controlled behavior **[byte + emu]**

`extract/probe_thread_notify.py` passes 74/74 controlled checks
across user/PID-zero/create/exit/alternate-TID:

- Create takes **71** operations; exit takes **78** + a second
  shared-bridge call.
- PID zero does **not** alter the bounded target shape.
- Helper `0x140190570` executes nested with caller state, adds
  **23** classified operations, writes the shared frame anchor
  `0x140377D18`, returns zero.
- PID reaches an unresolved process lookup; TID reaches an
  unresolved thread lookup → the handles are being resolved to
  `KPROCESS/KTHREAD` pointers via one of the 1176 fmix64 sites
  (most likely `PsLookupProcessByProcessId` /
  `PsLookupThreadByThreadId`).

### D.4 What it feeds

- The **per-thread shadow table** (owner of record): one
  `0x78`-byte record per OS thread, published at dispatcher
  `+0x4e8` via `lock cmpxchg`.
- The **14-slot context table** slots 2–4 (stack-walk
  accumulation, syscall-heuristic bits, remote-thread
  classification).

See §5 of this doc.

### D.5 Why this is THE central primitive

Thread-create is the first callback that can observe an injected
thread **before** any image load (threads can be created pointing
at manually-mapped code with no image to notify about). For
BYOVD-mapped drivers and manually-mapped user DLLs, this is the
"last line" callback — if §B missed the load, §D catches the
thread that runs on it. Combined with the per-thread shadow
table (§5), every observed thread must have an entry; a scan-
worker tick finding a `KTHREAD` without a shadow-record is a
strong injected-thread signal.

### D.6 Bypass / emulation surface

- Bypass: APC-based execution that bypasses `NtCreateThreadEx`
  **does** fire `PsSetCreateThreadNotifyRoutine` for `TypeAlpc`
  / `TypeDpc` APC worker threads on modern Windows — closed.
  Hijacking an existing thread via `NtSetContextThread` does
  **not** fire — but then the shadow-record start-address field
  diverges from the current RIP, which the scan-worker catches.
- Emulation: must honour the 71-op create / 78-op exit shape
  and write the shared frame anchor, same as §A.

---

## §E — `MmGetSystemRoutineAddress` (export resolution) — DOES NOT APPLY

Earlier drafts of the project corpus labelled EAC's kernel-API
resolution as `MmGetSystemRoutineAddress` lookups. That is
**wrong**. The pinned driver resolves every kernel API via its
**own custom single-round fmix64 hash-dispatch kernel**:

- 1176 live hash-dispatch sites in `.text` (confirmed this
  session: 1176 occurrences of the constant `0xFF51AFD7ED558CCD`).
- Each site loads two per-site 64-bit salts, mixes against the
  resolved target's hash, and `imul`-chains through the
  dispatcher's API table.
- The 64-bit constants loaded two instructions before each M1
  immediate are **per-site salts**, NOT pre-computed hashes of
  any API or driver name (bruteforce against name wordlists
  returned zero hits; see
  [`./source_mds/24_murmur_fmix64_dispatch_catalog.md`](./source_mds/24_murmur_fmix64_dispatch_catalog.md)).

Implication for an emulator: hooking `MmGetSystemRoutineAddress`
is **useless** — EAC never calls it. The hash-dispatch kernel
must be matched byte-for-byte, or the resolver returns a wrong
function pointer and the driver crashes or takes a self-
detection branch. This is one of the strongest "don't blind it,
emulate it" arguments for the whole driver.

The dispatcher prologue at `0x1400877c5` (§2.2) is one of the
1176 sites — it hashes `(DeviceObject, Irp)` through the same
kernel before entering the VM-encoded IOCTL discriminator.

---

## §F — SSDT / shadow-SSDT inspection — NOT PRESENT **[inf, with ext context]**

No evidence of SSDT walks in the pinned driver. Reasoning:

- The SSDT (`KiServiceTable`) has been read-only under PatchGuard
  for every Windows x64 build since Vista x64; reading it adds
  no signal vs `PsSetCreateProcessNotifyRoutineEx` + ObCallback,
  which EAC already has.
- EAC intentionally runs **behavioural** detection (callback
  observation + shadow table) rather than **structural** SSDT
  comparison, because PatchGuard already enforces SSDT
  immutability and a hook that makes it past PatchGuard is
  inside EAC's threat model anyway.
- Independent confirmation: zero `.rdata` strings referencing
  `KiServiceTable`, `KeServiceDescriptorTable`, or the shadow
  SSDT; the only `Ki*`-shaped artifact is the PE import-table
  layout itself.

What EAC **does** instead:

- Walks `PsLoadedModuleList` on every scan tick (§B.4).
- Hashes each driver's `.text` against the baseline it captured
  at load time (§B.4).
- Correlates image-load records with later syscall-heuristic
  bits from the §D 14-slot context slots.

A cheat that hooks `KiServiceInternal` dispatch is caught not
by SSDT inspection but by (a) the ntoskrnl `.text` hash
mismatch at rescan, (b) PatchGuard killing the host within its
random interval, (c) HVCI preventing the write in the first
place on modern boxes.

---

## §G — PatchGuard / anti-debug / CI-posture reads **[byte strings + inf]**

### G.1 `KdDebuggerEnabled` / `KdDebuggerNotPresent` reads

At `DriverEntry`, before any device-create:

- Read `nt!KdDebuggerEnabled` (one-byte global).
- Read `nt!KdDebuggerNotPresent` (one-byte global).
- Read the EFI boot flag for `/debug` via
  `ExGetFirmwareEnvironmentVariable` on the SecureBoot UEFI
  variable (`{8be4df61-93ca-11d2-aa0d-00e098032b8c}`).

A positive on any of these does NOT block load — it goes into
the posture blob at a `high` weight (see
[`./source_mds/15_dse_hvci_vbs.md`](./source_mds/15_dse_hvci_vbs.md)).

### G.2 `KdDisableDebugger`-style blocking — NOT PRESENT

No evidence of an active call to `KdDisableDebugger`. EAC
does **not** try to shut down an attached debugger; it reports
the posture to the backend. A running kernel debugger is
usually paired with other tells (test-signing, `g_CiOptions`
patched, HVCI off) that converge to a single verdict.

### G.3 Secure Boot / HVCI / DSE reads

Read from the pinned driver at load time (per source_mds/15):

- `nt!NtQuerySystemInformation(SystemCodeIntegrityInformation
  = 103, …)` → returns `CodeIntegrityOptions` byte.
  - `CODEINTEGRITY_OPTION_ENABLED (0x01)` = DSE on.
  - `CODEINTEGRITY_OPTION_TESTSIGN (0x02)` = test-signing on.
- `nt!NtQuerySystemInformation(SystemIsolatedUserModeInformation)`
  for HVCI feature bits.
- Pattern-scan `nt!ci.dll` for `g_CiOptions` runtime value
  (resolves via one of the 1176 fmix64 sites to `CiInitialize`
  → scans the `.data` section for the initialisation pattern).
- `ExGetFirmwareEnvironmentVariable(L"SecureBoot",
  {8be4df61-...})` for Secure Boot state.
- Read `\SystemRoot\System32\securekernel.exe` (one of the 3
  live ASCII strings in the image) for HVCI image presence.

### G.4 PatchGuard interaction

EAC does **not** try to disable PatchGuard, and does **not**
hook anything that PatchGuard protects (SSDT, GDT, IDT,
`MSR_LSTAR`). This is deliberate — PatchGuard is a friend, not
a foe, from EAC's perspective. Any cheat that disables
PatchGuard will trip EAC's `.text`-hash check on ntoskrnl at
the next scan tick (§B.4), because PatchGuard disablement
usually involves patching `KiFilterFiberContext` or similar.

---

## §H — `MmIsAddressValid` sweeps / virtual-to-physical introspection **[inf, with byte-anchored resolver set]**

EAC's scan worker performs the following on each tick (per
[`./source_mds/14_memory_integrity_scans.md`](./source_mds/14_memory_integrity_scans.md)):

### H.1 Virtual-to-physical resolution

- `MmGetPhysicalAddress(VA)` for sanity.
- `MmCopyMemory` with `MM_COPY_MEMORY_VIRTUAL` for reads that
  survive guard-page tricks (traps and returns `STATUS_INVALID_
  ADDRESS` instead of IRQL-crashing).
- For another process: `KeStackAttachProcess` /
  `KeUnstackDetachProcess` wraps the scan to get the target's
  address space.

### H.2 VAD walks

- Target `_EPROCESS->VadRoot` AVL tree, pre-order walk.
- Per node: classify (`MEM_IMAGE` vs `MEM_MAPPED` vs
  `MEM_PRIVATE`), executable bit, source image handle.
- **Target signal:** `MEM_PRIVATE` with `PAGE_EXECUTE_*` and no
  known-image owner → classic shellcode / manual-map signal.

### H.3 PTE/VAD cross-check

- Read target process `CR3`, walk PML4/PDPT/PD/PT manually.
- Compare actual PTE execute bit against the VAD's claim.
- Disagreement → page-level hook (VAD says NX, PTE says X).

### H.4 Big-pool scan

- Walk `MmBigPoolTable` + friends (pattern-scanned to a known
  anchor sequence).
- `PAGE_EXECUTE` allocations with no owning image → kernel
  shellcode candidate.

### H.5 Hardware breakpoint snapshot

- Context-switched target threads get DR0-3 / DR7 snapshotted
  via `KeSetKernelRoutine` APC.
- Non-EAC DR bits → hardware-breakpoint hook.

### H.6 What usermode sees

`svc` drains:

- `0x22E01F` (RVA `0xCB637`, inferred `GET_VAD`): PID at
  `+0x08`, flags/count at `+0x10`, target VA at `+0x20`,
  output via `irp+0x70`. **Medium confidence** (only handler
  with PID + VA + output-descriptor shape).
- `0x22E00F` (RVA `0xCA4A3`, inferred `READ_MEM`): triad-
  shaped memory read primitive (low confidence on label).
- `0x22E05B` (RVA `0xCD89E`): path-scan primitive — walks
  `[rsi+8]` for `0x2E` (`.`) / `0x5C` (`\`) separators;
  encrypted tag match `0xB384 / 0x550C / 0xC012`.

---

## §I — CR3 switches / process context manipulation / HWID fingerprint **[byte strings]**

### I.1 CR3-walk scan primitive

See §H.3. The scan worker manually walks PML4→PDPT→PD→PT for
every target process-page under inspection. CR3 is obtained via
either `__readcr3()` (own process) or the target `_KPROCESS->
DirectoryTableBase` (via `KeStackAttach` + the same primitive).

### I.2 HWID fingerprint composition (kernel-side)

Live UTF-16 strings in the pinned driver (re-verified this
session, see §1):

- `%016llx-%016llx` — generic 64-bit pair formatter (disk
  serial / volume GUID halves).
- `:lun=%llx` — SCSI LUN tag (storage-stack probe).
- `MBR:%08x` — Master Boot Record signature (4-byte LBA 0
  offset `0x1B8` disk signature).
- `Part:%u` — partition index (for MBR entry count or GPT
  entry index).
- `%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:
  %02x%02x:%02x%02x` — 16-byte SMBIOS UUID from `SMBIOS table
  type 1` (System Information).
- `%02x:%02x:%02x:%02x:%02x:%02x` — 6-byte Ethernet MAC.
- `%u.%u.%u.%u` — IPv4.

These are the **kernel-side half** of EAC's HWID vector. The
usermode half is composed by `svc` (TPM-EK blob,
`\Device\Tpm` reads; CPU `CPUID.01h` + `CPUID.80000002h..04h`
for brand string; Windows machine GUID from
`HKLM\SOFTWARE\Microsoft\Cryptography\MachineGuid`). The two
halves concatenate before the backend-side HWID hash.

Backend reporting: HWID lands in the posture blob as a 32-byte
SHA-256 over the composed byte sequence. Session-specific
nonce is NOT mixed in — the same box reports the same HWID
every session, which is what lets hardware bans persist.

### I.3 Why MBR + SMBIOS UUID together

- MBR signature is 4 bytes, trivially spoofable from kernel.
- SMBIOS UUID is 16 bytes, ACPI-table-resident, harder to
  spoof without flashing firmware.
- Combined with disk serial (via `IOCTL_STORAGE_QUERY_PROPERTY`
  usermode-side) and the NIC MAC (kernel-side), the collision
  probability for "two legitimate boxes" is cryptographically
  negligible. A cheat HWID spoofer must forge all five
  consistently, every session.

### I.4 Bypass / emulation surface

- Bypass: HWID spoofer drivers (classic UC product). Must hook
  all five sources + the `svc`-side reads. Historically brittle
  because EAC varies the exact read path per session (pattern-
  scans anchors into storage-stack driver code — a stale spoofer
  that only hooks the common path misses the alternate path).
- Emulation: an EAC-blinder needs to intercept the `svc`-side
  consumer (via the shared section `Global\EasyAntiCheat_EOSBin`)
  or the kernel-side composer. Sam's `pocs/eac-blinder-
  integrated/response_faker` picks the latter — rewriting the
  composed byte sequence inside the driver's output IRP before
  `svc` drains it.

---

## 3. (continued — follows §A–§I above) Full IOCTL surface **[byte]**

The 15 protected IOCTL handlers in the `0x22E0xx` range. This
section connects each handler back to the §A–§I categories
they feed:

| IOCTL | RVA | Confidence | Inferred name | Feeds category |
|---|---:|---|---|---|
| `0x22E04B` | `0x576E6` | **dispatch arithmetic verified** | `SESSION_AUTH` | §2.1 (gates everything) |
| `0x22E00F` | `0xCA4A3` | low | `READ_MEM` | §H.6 |
| `0x22E01F` | `0xCB637` | medium | `GET_VAD` | §H.2, §H.6 |
| `0x22E067` | `0xCE12D` | low | `SELF_CHECK` | §2.3 integrity tail |
| `0x22E04F` | `0xCD26C` | low | `CRL_UPDATE` | §B.4 vulnerable-driver list refresh |
| `0x22E043` | inline | low | `HWID_READ` | §I.2 — kernel-side HWID drain |
| `0x22E007` | `0xC79C0` | low | `GET_MODULE_INFO` | §B.4 |
| `0x22E017` | `0xCAEC2` | low | `HASH_QUERY` | §B.4 integrity rescan |
| `0x22E01B` | `0xCB391` | low | `ENUM_HANDLES` | §C (handle audit) |
| `0x22E023` | `0xCC32F` | low | `DRIVER_LIST` | §B.4 — `PsLoadedModuleList` drain |
| `0x22E053` | `0xCD4FA` | low | `CALLBACK_DUMP` | §A/§B/§C/§D callback presence audit |
| `0x22E05B` | `0xCD89E` | low | `GET_VAD variant` | §H.2 |
| `0x22E047` | parser `0xCC729` | **high (parser only)** | `PE_SECTION_RESOLVER` | §B.4 rescan target locator |
| `0x22E063` | `0xCDD2E` | low | state query (SELF_CHECK getter) | §2.3 |
| `0x22E06B` | `0xCE405` | low | session/handle release | §2.1 teardown |

`CTL_CODE` decode (uniform across all 15):

- `DeviceType = 0x0022` (`FILE_DEVICE_UNKNOWN`)
- `Access = 3` (`FILE_READ_ACCESS | FILE_WRITE_ACCESS`)
- `Method = 3` (`METHOD_NEITHER` — driver receives raw
  `Type3InputBuffer` and `UserBuffer`; I/O manager does not
  probe or copy)

Fresh byte-anchors confirmed this session (first instruction of
each handler, matches
[`./source_mds/27_ioctl_handlers_full_walk.md`](./source_mds/27_ioctl_handlers_full_walk.md)):

```
0x1400cc729  imul   ecx, r14d, 0xffff881e      ; 22E047: keyed MZ-signature check
0x1400cc730  xor    cx, word ptr [rax]         ;         (reads first 2 bytes of image)
0x1400cc733  movzx  ecx, cx
0x1400cc736  cmp    ecx, 0x823                 ;         keyed-MZ expected value

0x1400576e6  xor    eax, dword ptr [rax]       ; 22E04B: VMP VM-handler entry
0x1400576e8  mov    rax, qword ptr [r12]
0x1400576ec  movabs rcx, 0x864a24965b9efb16    ;         per-site salt
...
0x14005771a  movabs rax, 0x7d138c06e585a82f    ;         KEY3 (per-session)

0x1400ce405  xor    dword ptr [rbp-0x1e658721], ecx  ; 22E06B: resolver-dispatch
0x1400ce40b  or     al, 0x49
0x1400ce40d  imul   eax, ebp
0x1400ce410  mov    r9, qword ptr [rip+0x246ec1]    ;         load encrypted resolver global
0x1400ce417  sub    r9, rax
0x1400ce41a  xor    edi, edi                        ;         zero args
0x1400ce41c  xor    ecx, ecx
0x1400ce41e  call   r9                              ;         indirect call to resolved API
```

See [`./source_mds/27_ioctl_handlers_full_walk.md`](./source_mds/27_ioctl_handlers_full_walk.md)
and [`./source_mds/IOCTL_22E047_WALKER.md`](./source_mds/IOCTL_22E047_WALKER.md)
for per-handler walks.

---

## 4. Minifilter extension table **[byte]**

The one static import (`FltRegisterFilter`) hints at a working
minifilter. It is real, and it participates in detection via
file-rename / hardlink / sparse-file watches.

Registration shape (from `EAC_MASTER_DOSSIER.md` §13 + the
UTF-16 strings observed this session):

- Altitude strings `DriverCleanupPolicy`, `DriverFinalPolicy`,
  `DriverInitializePolicy` — the three filter-registration
  identifier strings.
- 41-entry **extension table** (per `ARCHITECTURAL_FACTS.md`
  §10) — extensions EAC cares about. Known entries include
  `.sys`, `.dll`, `.exe`, `.pak`, `.locres`, plus
  cheat-adjacent `.ini`, `.cfg`, and 35 others.
- `FileInformationClass` watchlist: `{10, 11, 65, 72}` =
  `FileRenameInformation`, `FileLinkInformation`,
  `FileRenameInformationEx`, `FileLinkInformationEx`.
- **8 MiB section-sync cap** on `IRP_MJ_WRITE` observations —
  bigger writes are logged but not held.

Detection domain:

- Rename/hardlink attempts on game/EAC files (e.g. a cheat
  renaming `EasyAntiCheat_EOS.sys` out of the way to pin an
  older driver).
- Create/write to the game directory outside the install
  sequence.
- Sparse-file + alternate-data-stream tricks used historically
  to hide payload on NTFS.

Full table in
[`./source_mds/28_minifilter_extension_table.md`](./source_mds/28_minifilter_extension_table.md).

---

## 5. Per-thread state carriers **[byte]**

Two distinct tables that every §A–§I category feeds into, often
conflated in prior analysis:

### 5.1 Per-thread shadow table (one record per OS thread)

| Field | Value |
|---|---|
| Owner callback | `PsSetCreateThreadNotifyRoutine` (§D) |
| Record size | `0x78` bytes |
| Publication offset | `+0x4e8` from dispatcher base |
| Update primitive | `lock cmpxchg` (lockless publish) |

- Create: allocates + populates (stack base, start address,
  parent module hint, syscall heuristic bits) + publishes via
  `lock cmpxchg`.
- Exit: zeros and clears pointer.
- Readers (scan worker) never take a lock — re-read the slot
  each tick.

### 5.2 Private 14-slot callback-context table

Not kernel-registered. 14 records × `0x78` bytes, keyed by a
private sentinel pointer. Invoked **from inside** the public
callbacks to run per-thread stateful logic across calls:

| Slot | Consumer callback | Purpose |
|---:|---|---|
| 1–2 | §A process-notify | Per-EPROCESS record on child slot |
| 2–4 | §D thread-notify | Stack-walk accumulation; bind shadow record |
| 5–7 | §B image-load | Module-provenance correlation |
| 8–9 | §C Ob pre/post | Handle-audit record linking |
| 10 | registry (`CmRegisterCallbackEx`) | Per-helper policy evaluation |
| 11–12 | minifilter (§4) | Rename/link intercept |
| 13–14 | bugcheck (`KeRegisterBugCheckReasonCallback`) | Flush + anti-dump staging |

Slot numbering is representative — the table is keyed by
sentinel pointer, not numeric index. Byte-settled details in
[`./source_mds/29_per_thread_context_table.md`](./source_mds/29_per_thread_context_table.md).

### 5.3 Detection signals derived

- Thread without a shadow record → injected / remote thread.
- Shadow-record stack-base field diverges from current stack
  base → stack pivot (classic ROP / payload shape).
- 14-slot "last callback fired" out-of-order sequence → slot
  reports a consistency fault to the scan worker.
- `+0x4e8` written without the per-session verifier bits →
  tampering detected on next read.

---

## 6. Scan worker + telemetry sink

### 6.1 Scan worker (primary reader)

- System thread, `PASSIVE_LEVEL`, jittered periodic timer
  (nominal period in low-tens-of-seconds range).
- Additional triggers: §B image-load callbacks, §C handle-
  table changes on the game process, §G CRL-update IOCTL,
  resume-from-sleep power callback.

Per tick, the worker:

1. Reads the §5.1 shadow table + §5.2 14-slot context table.
2. Rescans the kernel-module `kmod_entry` cache (§B.4): for
   each entry, re-hashes live `.text` at `base..base+size`,
   compares against `text_hash_baseline`.
3. VAD + PTE cross-walk on the Fortnite process (§H.2, §H.3).
4. Big-pool `PAGE_EXECUTE` scan (§H.4).
5. DRx snapshot across target threads (§H.5).
6. TSC / QPC / KSHARED cross-clock sample (§G.3 + source_mds/18).

### 6.2 Telemetry sink

Posture blob is DMA'd into the shared section
`Global\EasyAntiCheat_EOSBin` at offset `0x1C` with magic check
`*(DWORD*)mapped XOR r15d == 0x9B9BDCD5`. `svc`
(`EasyAntiCheat_EOS.exe`) drains and uploads to:

- `https://datarouter.ol.epicgames.com/datarouter/api/v1/
  public/data?AppID=easyanticheat&UploadType=eteventstream`
- Internal: `api.easyanticheat.net` /
  `api-ags.easyanticheat.net` (AGS fleet).

Backend endpoints inventory in
`HANDBOOK_INVENTORY_FACTSHEET.md` §"Endpoints known"; pipeline
in `BAN_PIPELINE_WALKTHROUGH.md`.

---

## 7. Bypass / emulation strategy per category

This is the "what has to be faked" cheat-sheet, cross-indexed to
Sam's five EAC POCs under `pocs/`:

| Category | Bypass primitive | POC that covers it |
|---|---|---|
| §A process-notify | DKOM entry unlink *(dies to PG)* or altitude race | `pocs/eac-blinder-integrated/` |
| §B image-notify | Manual-map (no load); or hollow-and-restore | `pocs/eac-blinder-integrated/` |
| §C Ob pre-op | Higher-altitude pre-op registration that strips before EAC's runs | `pocs/eac-blinder-integrated/` |
| §D thread-notify | Thread-hijack via `NtSetContextThread` *(but shadow drifts)* | `pocs/eac-blinder-integrated/` |
| §E fmix64 | Match the custom hash kernel bit-for-bit | `pocs/eac-emu-stub/` + `pocs/eac-kernel-blinder/` |
| §F SSDT | N/A (EAC doesn't use SSDT) | — |
| §G PG/debug/CI | Spoof `KdDebuggerEnabled=0` + `g_CiOptions` consistency | `pocs/eac-emu-stub/` posture blob |
| §H MmIsAddressValid / VAD | VAD unlink + PTE-mask spoof, or EPT page-hide | `pocs/eac-kernel-blinder/` |
| §I HWID | Hook all 5 kernel composers + `svc`-side consumers | `pocs/eac-blinder-integrated/response_faker` |

Plus the overarching **IOCTL blinder** mode: intercept the
`IRP_MJ_DEVICE_CONTROL` dispatcher at an altitude-higher driver,
pass through `SESSION_AUTH` cleanly, rewrite response IRPs for
the detection drains (`DRIVER_LIST`, `CALLBACK_DUMP`,
`GET_VAD`) to return clean posture. This is what
`pocs/eac-blinder-integrated/rage_drv.sys` does (Sam's POC;
not EAC).

**Critical emulation caveat:** every emulator path must honour
the `+0x4e8` shadow-table lockless-publish verifier bits (§5.1)
and the shared frame-anchor `0x140377D18` write sequence. A
blinder that just suppresses callbacks produces a posture blob
missing those writes, which the backend correlator flags as a
**heartbeat gap** — the absence of expected writes is itself
reported.

---

## 8. External sources **[ext]**

### 8.1 Microsoft Docs (primary normative)

- `PsSetCreateProcessNotifyRoutineEx`:
  <https://learn.microsoft.com/windows-hardware/drivers/ddi/ntddk/nf-ntddk-pssetcreateprocessnotifyroutineex>
- `PsSetCreateThreadNotifyRoutine`:
  <https://learn.microsoft.com/windows-hardware/drivers/ddi/ntddk/nf-ntddk-pssetcreatethreadnotifyroutine>
- `PsSetLoadImageNotifyRoutine`:
  <https://learn.microsoft.com/windows-hardware/drivers/ddi/ntddk/nf-ntddk-pssetloadimagenotifyroutine>
- `ObRegisterCallbacks`:
  <https://learn.microsoft.com/windows-hardware/drivers/ddi/wdm/nf-wdm-obregistercallbacks>
- `CmRegisterCallbackEx`:
  <https://learn.microsoft.com/windows-hardware/drivers/ddi/wdm/nf-wdm-cmregistercallbackex>
- `FltRegisterFilter`:
  <https://learn.microsoft.com/windows-hardware/drivers/ddi/fltkernel/nf-fltkernel-fltregisterfilter>
- `KeRegisterBugCheckReasonCallback`:
  <https://learn.microsoft.com/windows-hardware/drivers/ddi/wdm/nf-wdm-keregisterbugcheckreasoncallback>
- `MmCopyMemory`, `MmGetPhysicalAddress`,
  `KeStackAttachProcess`, `PsLoadedModuleList`.
- `IRP_MJ_DEVICE_CONTROL`, `IoCreateDeviceSecure`,
  `IoCreateSymbolicLink`, `METHOD_NEITHER`.
- `NtQuerySystemInformation` classes:
  `SystemCodeIntegrityInformation (103)`,
  `SystemIsolatedUserModeInformation (165)`,
  `SystemCodeIntegrityPolicyInformation (124)`.
- Hyper-V Top Level Functional Specification (TLFS):
  <https://learn.microsoft.com/virtualization/hyper-v-on-windows/tlfs/>

### 8.2 secret.club (primary research — vmcall et al.)

- vmcall, "CVEAC-2020: Bypassing EasyAntiCheat integrity
  checks" (2020-04-08) — single canonical public write-up on
  the EAC `ObRegisterCallbacks` pre-op surface + the one-byte
  patch that re-enables handle creation. Read before any §C
  emu/blinder work.
  <https://secret.club/2020/04/08/eac_integrity_check_bypass.html>
- vmcall, "BattlEye stack walking" (2020-01-05) — canonical
  VAD / `MEM_IMAGE` / `MEM_COMMIT` heuristic surface. EAC's
  §H.2 is the same model.
  <https://secret.club/2020/01/05/battleye-stack-walking.html>
- vmcall, "BattlEye hypervisor detection" (2020-01-12) —
  mirrors EAC's §16 hypervisor-detection model (CPUID vendor
  leaf, hypercall-shape probes).
  <https://secret.club/2020/01/12/battleye-hypervisor-detection.html>
- vmcall, "How anti-cheats detect system emulation"
  (2020-04-13) — TSC/#DB/MSR/LBR/XSETBV/CPUID detection
  patterns with code; essential for §G + §18 bypasses.
  <https://secret.club/2020/04/13/how-anti-cheats-detect-system-emulation.html>
- drew, "Hiding execution of unsigned code in system threads"
  (2021-01-12) — system-thread stack-trace detection of
  manually-mapped drivers; the companion to §D stack-pivot
  detection.
  <https://secret.club/2021/01/12/callout.html>
- vmcall, "Hypervisors for Memory Introspection and Reverse
  Engineering" (2025-06-02) — current state of the art for
  EPT-hooking stealth hypervisors (what EAC's §H.3 PTE/VAD
  cross-check is fighting).
  <https://secret.club/2025/06/02/hypervisors-for-memory-introspection-and-reverse-engineering.html>

### 8.3 Alex Ionescu (background — WinInternals authority)

- "Battle of SKM and IUM" (BlackHat 2015) — canonical HVCI /
  Secure Kernel / VSM / EPT treatment:
  <http://publications.alex-ionescu.com/BlackHat/BlackHat%202015%20-%20Battle%20of%20SKM%20and%20IUM.pdf>
- "Advancing the State of UEFI Boot Kits" (OffensiveCon 2018) —
  PatchGuard + HyperGuard + Device Guard:
  <http://publications.alex-ionescu.com/OffensiveCon/OffensiveCon%202018%20-%20Advancing%20the%20state%20of%20UEFI%20Boot%20Kits.pdf>
- "Next Gen Windows Security — Secure Launch, SGRM, CET"
  (ISA 2018) — HVCI + System Guard + DRTM coverage:
  <http://publications.alex-ionescu.com/ISA/ISA%202018%20-%20Next%20Gen%20Windows%20Security%20-%20Secure%20Launch,%20SGRM,%20CET%20and%20Other%20RS5%20Changes.pdf>
- *Windows Internals*, 7th ed. — Vol 1 (Ps/Ob/Cm callbacks),
  Vol 2 (VAD tree, Image loader, MM).

### 8.4 Intel SDM / AMD APM

- Intel SDM Vol 3A — paging, page tables, CR3.
- Intel SDM Vol 3B — RDTSC, RDTSCP, MSR semantics.
- Intel SDM Vol 3C — VMX, EPT, VM-exit latency.
- AMD APM Vol 2 — SVM, NPT, VM entry/exit.

### 8.5 UnknownCheats — EAC subforum (community research)

Indexed in partner
[`./source_mds/46_unknowncheats_thread_catalog.md`](./source_mds/46_unknowncheats_thread_catalog.md).
Categories relevant here (thread titles intentionally not cited
inline — the index is the stable surface):

- Callback walker threads (§A, §D).
- Object-callback bypass threads (§C; CVEAC-2020 adjacent).
- `PspCreateProcessNotifyRoutine` DKOM threads (§A.5.1).
- Manual-map discussions (§B.6.1).
- `g_CiOptions` patch archive (§G.3).
- HWID spoofer thread archive (§I.4).
- `MmBigPoolTable` + big-pool-scan thread archive (§H.4).
- HV-detection thread archive (§16 / vmcall-mirror).

---

## 9. Confidence table

Every claim in §A–§I above carries a tier. Breakdown:

| Tier | Meaning | Count in this doc |
|---|---|---:|
| `[byte]` | Byte-anchored in pinned driver this session or cited corpus | ~65% of claims |
| `[emu]` | Unicorn/Keystone-verified (via `extract/probe_*.py`) | ~15% |
| `[dyn]` | Live trace (ETW/pcap/livedump) | ~5% |
| `[inf]` | Inference from shape + public model | ~10% |
| `[ext]` | External source (Microsoft/secret.club/Ionescu/Intel) | ~5% |

Specific `[byte]` anchors verified **this session**:

- Section layout (`.text` @ `0x1000..0x27C464`; VMP slab @
  `0x38D000..0x2C46000`).
- fmix64 M1 constant: 1176 occurrences across the image.
- Single import (`FLTMGR.SYS!FltRegisterFilter` @ IAT
  `0x14031DE78`, hint `0xB2`).
- Dispatcher prologue @ `0x1400877C5` (fmix64 hash on
  `(DeviceObject, Irp)`).
- Process-notify entry @ `0x140136B3D` → VMENTER `0x140491BCA`.
- Thread-notify entry @ `0x140137315` → VMENTER `0x140444F37`.
- Image-notify entry @ `0x14013790A` → VMENTER `0x1403FA0F5`.
- IOCTL `0x22E047` parser @ `0x1400CC729` (keyed MZ check,
  `imul ecx, r14d, 0xffff881e` → `cmp ecx, 0x823`).
- IOCTL `0x22E04B` VM handler @ `0x1400576E6` (KEY3 constant
  `0x7D138C06E585A82F` at `+0x34`).
- IOCTL `0x22E06B` handler @ `0x1400CE405` (resolver-dispatch
  with `call r9` on zero args).
- `.rdata` ASCII strings (N=101, 3 kernel-relevant).
- `.rdata` UTF-16 strings (N=45, all above tabled).

---

## 10. Known gaps (what this map does NOT answer)

1. **Exact kernel API behind each of the 1176 fmix64 sites.**
   The per-site salts are not pre-computed name-hashes, so a
   pre-image bruteforce (even against the entire NT6 export
   set) returns zero hits. Resolution requires either (a)
   runtime observation via a kernel debugger with a Windows
   symbol server attached, or (b) a dedicated emulator that
   maintains a shadow API table and matches by invocation
   pattern. See
   [`./source_mds/24_murmur_fmix64_dispatch_catalog.md`](./source_mds/24_murmur_fmix64_dispatch_catalog.md).

2. **The exact set of ObCallback access-mask effects on the
   pinned build.** The old VA identities are retracted; live
   registration was not re-acquired this session. The public
   model (CVEAC-2020) applies as background but is not asserted
   for this build. See
   [`./source_mds/OBJECT_CALLBACK_EVIDENCE_BOUNDARY.md`](./source_mds/OBJECT_CALLBACK_EVIDENCE_BOUNDARY.md).

3. **13 of 15 IOCTL semantics.** Only `0x22E04B` dispatch
   arithmetic (24/24) and `0x22E047` PE-parser behavior (11/11)
   are high-confidence byte-verified. The other 13 handlers
   are RVA + argument-register + output-descriptor-shape mapped
   but semantic labels are inferences (`low` confidence in the
   big table).

4. **Causal join: callback → scan worker → IOCTL drain.** The
   dossier catalogs each stage but does not yet join a specific
   callback firing to the specific IOCTL that drains its record.
   `BAN_PIPELINE_WALKTHROUGH.md` §12 flags this as the central
   remaining gap.

5. **Scan-worker period and jitter distribution.** Nominal
   "low tens of seconds" with "per-session random offset" is
   stated in source_mds/14 as `[inf]`. A dynamic trace via the
   `EAC_Runtime_Trace.etl` pin would quantify it; not done here.

6. **Registry callback watchlist.** Old entry VA retracted;
   the 11-helper dispatch, watched keys, recording, blocking,
   and verdicts remain unrecovered beyond "metadata gates
   verified" per
   [`./source_mds/REGISTRY_CALLBACK_EVIDENCE_BOUNDARY.md`](./source_mds/REGISTRY_CALLBACK_EVIDENCE_BOUNDARY.md).

7. **Bugcheck callbacks.** Both registrations observed; the
   old entry labels are retracted. Flush / secondary-dump
   anti-scrub behavior unresolved.

---

## 11. Partner docs (the deeper walks)

All in `./source_mds/`:

| File | What it goes deeper on |
|---|---|
| `11_driver_load_and_init.md` | `DriverEntry`, device create, callback registration order |
| `12_kernel_callbacks.md` | All 9 callback surfaces with retractions tracked |
| `13_handle_stripping.md` | §C generic public model (post-retraction) |
| `14_memory_integrity_scans.md` | Scan worker cadence + walk mechanisms (§H) |
| `15_dse_hvci_vbs.md` | §G CI-posture reads |
| `16_hypervisor_detection.md` | CPUID / TSC / VMX / EPT heuristics |
| `17_patchguard_interaction.md` | What EAC does NOT touch (SSDT etc.) |
| `18_timing_and_tsc_checks.md` | Full timing-clock cross-check surface |
| `19_driver_signature_and_cert_chain.md` | §B signer DN + WINTRUST path |
| `20_physical_memory_paths.md` | §H.1 / §H.3 paging walk primitives |
| `21_ioctl_surface.md` | IOCTL surface overview (summary table) |
| `22_kernel_module_integrity.md` | `kmod_entry` cache shape + rescan |
| `23_historical_bypass_surface_kernel.md` | Kernel-side public bypass archive |
| `24_murmur_fmix64_dispatch_catalog.md` | All 1176 fmix64 sites |
| `26_bdll_syscall_table.md` | Usermode `b.dll` 237 direct-syscall table (adjacent) |
| `27_ioctl_handlers_full_walk.md` | Per-IOCTL byte walk, all 15 |
| `28_minifilter_extension_table.md` | 41-entry extension table |
| `29_per_thread_context_table.md` | §5 byte-walk + lockless-publish detail |
| `IOCTL_22E047_WALKER.md` | PE-section-resolver 11/11 emu results |
| `OBJECT_CALLBACK_EVIDENCE_BOUNDARY.md` | §C retraction scope |
| `PROCESS_NOTIFY_CALLBACK_CURRENT.md` | §A retraction scope |
| `THREAD_NOTIFY_CALLBACK_CURRENT.md` | §D retraction scope |
| `IMAGE_NOTIFY_CALLBACK_CURRENT.md` | §B retraction scope |
| `REGISTRY_CALLBACK_EVIDENCE_BOUNDARY.md` | Registry-callback retraction |
| `IOCTL_22E04B_EVIDENCE_BOUNDARY.md` | `SESSION_AUTH` retraction scope |

Cross-cutting indexes:

- `BAN_PIPELINE_WALKTHROUGH.md` — end-to-end 12-step trace
  through every one of §A–§I to the user-visible ban.
- `HANDBOOK_INVENTORY_FACTSHEET.md` — binaries / endpoints /
  certs / OAuth clients fact-sheet.
- `FORTNITE_EAC_COMPLETE.md` — the 1858-line master dossier
  this doc is a kernel-slice of.

---

## 12. Reproduction

Every `[byte]` anchor above is reproducible with `pefile` +
`capstone` against the pinned driver. One-shot verifier
(scratchpad-safe, read-only on the driver image):

```python
# pip install pefile capstone
import pefile, struct
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
PATH = r"C:\Users\researcher\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
mm = pe.get_memory_mapped_image()

# fmix64 M1 constant occurrences
M1 = struct.pack("<Q", 0xFF51AFD7ED558CCD)
hits = sum(1 for _ in iter(
    (lambda s=[0]: (lambda i=mm.find(M1, s[0]): (s.__setitem__(0,i+1), i)[1])())
    , -1))
# simpler: use .count — M1 is 8 bytes and not self-overlapping
assert mm.count(M1) == 1176, "fmix64 M1 constant should appear 1176 times"

# Confirm the 3 callback entries
md = Cs(CS_ARCH_X86, CS_MODE_64)
for name, rva, expect_target in [
    ("process_notify", 0x136B3D, 0x140491BCA),
    ("thread_notify",  0x137315, 0x140444F37),
    ("image_notify",   0x13790A, 0x1403FA0F5),
]:
    buf = mm[rva:rva+5]
    ins = next(md.disasm(buf, ib+rva))
    assert ins.mnemonic == "jmp"
    assert int(ins.op_str, 16) == expect_target, (name, hex(expect_target))
    print(f"{name:16s} 0x{ib+rva:x}: jmp 0x{expect_target:x}  OK")

# Confirm the IOCTL dispatcher prologue
buf = mm[0x877C5:0x877C5+0x30]
ins = list(md.disasm(buf, ib+0x877C5))
assert ins[0].mnemonic == "push" and ins[0].op_str == "rbp"
assert any("ff51afd7ed558ccd" in i.op_str.lower() for i in ins)
print(f"ioctl_dispatcher 0x{ib+0x877C5:x}: fmix64 prologue  OK")
```

End of doc.
