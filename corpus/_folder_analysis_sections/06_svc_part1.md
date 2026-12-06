# Section 06: Service (EasyAntiCheat_EOS.exe) — Part 1

Consolidated from 26 analysis files covering the EAC Windows service binary. The service is a 32-bit (I386) PE, image base `0x400000`, on-disk size 1,041,336 bytes (~0.99 MiB), 5,236 functions, 245 IAT symbols from 9 DLLs, with both standard IAT binding and runtime `LoadLibrary+GetProcAddress` resolution. It runs under the SCM as service `EasyAntiCheat_EOS`, reads the on-disk `EasyAntiCheat_EOSSys` cached binary, populates a 96 MiB named shared section (`Global\EasyAntiCheat_EOSBin`) for sibling modules (adll/bdll/driver), and emits 24 distinct `AntiCheat.*` telemetry events to Epic Analytics.

---

## Binary fingerprint (I386)

| Property | Value |
|---|---|
| File | `EasyAntiCheat_EOS.exe` |
| Machine | `0x14c` (I386, 32-bit x86) |
| ImageBase | `0x00400000` |
| On-disk size | 1,041,336 B (~0.99 MiB) |
| `.rdata` VA | `0x004b0000`, size `0x21200` (135,680 B) |
| `.text` raw offset | `0x400` (VA `0x401000`) |
| Function count | 5,236 (1,341 cataloged in semantic/manual tables) |
| IAT imports | 245 (9 DLLs) |
| Linking | static IAT + runtime `GetProcAddress` |
| Entry point | `0x483840` |
| Service name | `EasyAntiCheat_EOS` |
| Service display | `Easy Anti-Cheat Service (EOS)` |
| Driver file (cached) | `EasyAntiCheat_EOSSys` |
| Shared section | `Global\EasyAntiCheat_EOSBin` (96 MiB, `0x6000000`) |
| Driver event names | `Global\EasyAntiCheat_EOSEventDriver`, `Global\EasyAntiCheat_EOSEventGame`, `Global\EasyAntiCheat_EOSEventModule` |

**Critical observation:** at 1 MiB the entire PE cannot hold the 24-96 MiB bdll payload. Therefore the bdll is **sourced off-disk**, decrypted into the shared mapping. No `ntdll` decompression APIs are imported (no `RtlDecompressBuffer*`). No high-entropy region >= 32 KiB in any non-code section.

---

## CRT startup disasm

Entry point `0x483840`:

```
0x483840: call 0x48384a   # __security_init_cookie
0x483845: jmp  0x4836b2   # CRT startup body
```

CRT startup body `0x4836b2` (direct calls fanning out):

| Call site | Target | Role |
|---|---|---|
| `0x4836b9` | `0x46a620` | EH frame register (`__SEH_prolog`-class) |
| `0x4836c0` | `0x44cab4` | `_initterm`-wrapper (init-flag guard) |
| `0x4836da` | `0x44ca65` | second init-check helper |
| `0x483706` | `0x495ebc` | `_initterm` block A (CRT global ctors) |
| `0x48372c` | `0x495e91` | `_initterm` block B (post-CRT ctors) |
| `0x483747` | `0x44ca97` | commit init state |
| `0x48374d` | `0x48393e` | `__onexit`-table fetch |
| `0x48375b`, `0x483781` | `0x44c9ce` | validate `onexit` entry |
| `0x48378d` | `0x4926ff` | invoke onexit callback |
| `0x483775` | `0x483944` | second `__onexit`-table fetch |
| `0x483793` | `0x4958f9` | `_GetMainArgs`-class |
| `0x48379a` | `0x488df2` | `__p__environ` |
| `0x4837a1` | `0x488dec` | `__p___argv` |
| `0x4837aa` | **`0x42ae10`** | **`main(argc, argv, envp)`** |
| `0x4837b4` | `0x46a458` | `_cexit`-guard |
| `0x4837c1` | `0x4926e1` | terminate |
| `0x4837ca` | `0x44caed` | atexit-tail |

Key fact: `main` is at **`0x42ae10`**. The CRT uses standard VS runtime: SEH-guarded `_initterm` double-block ctor loop then invokes `main`, then `_cexit` then `ExitProcess` (via `0x4927b8`). Static global `0x4d4904` is the init-once flag.

---

## BDLL file source + decrypt/populate

### On-disk file

| Attribute | Value |
|---|---|
| Filename | `EasyAntiCheat_EOSSys` (UTF-16LE, `.rdata` VA `0x004bd24c`) |
| CreateFileW call VA (primary) | `0x00424a7b` |
| Enclosing function | **`0x004246f0`** (0xcc4 bytes) — the "stager" |
| `SetEvent` (bdll-ready) | `0x00424eff` |
| Payload size | dynamic (register-sourced; likely `GetFileSizeEx`) |

The stager `0x004246f0` sequence (observed static chain):

1. `GetServicePath` (error string `"GetServicePath failed with %i."` at `0x4be632`)
2. `SetFileAttributesW` at `0x00424a47` — clear read-only on the cached file
3. `CreateFileW` x4 (delete / write / retry-with-Sleep / reopen for read):
   - `0x00424a7b` CreateFileW
   - `0x00424b61` CreateFileW
   - `0x00424bb7` CreateFileW
   - `0x00424c84` CreateFileW (reopen-for-read, error `"CreateFile for read failed with %i."`)
4. `WriteFile` at `0x00424bf0` — stream decrypted bytes to disk; nbytes from `edi`
5. `CloseHandle`
6. `SetEvent` at `0x00424eff` — publishes `[section_obj+0x10]` (bdll-ready; client preflight waits on this)
7. Registry writeback: `RegOpenKeyExW 0x004252d6` → `RegSetValueExW 0x00425300` → `RegCloseKey 0x0042531a` (Attestation key path)

Error/log strings extracted from stager fn `0x004246f0`:

- `"EasyAntiCheat_EOSSys"` @ `0x004bd24c`
- `"Invalid binary size."` @ `0x004beb0c`
- `"EAC unload timeout"` @ `0x004bd1bc`
- `"'%s' (pid: %i) is preventing EAC from starting"` @ `0x004bdc6a`
- `"Microsoft Platform Crypto Provider"` @ `0x004bd3aa`
- `"PcpTpmPersistentKeyBlob"` @ `0x004be094`
- `"OpaqueKeyBlob"` @ `0x004be0c4`

### Shared-section creator (`0x004243c0`)

- `CreateFileMappingW` call: `0x00424412`
  - `hFile = INVALID_HANDLE_VALUE (-1)`
  - `flProtect = PAGE_READWRITE (0x4)`
  - `dwMaximumSizeLow = 0x6000000` (96 MiB)
  - `lpName = L"EasyAntiCheat_EOSBin"` (prefixed `Global\` → `Global\EasyAntiCheat_EOSBin`)
  - result → `[esi+4]` (mapping handle)
- `MapViewOfFile` call: `0x00424436`
  - `dwDesiredAccess = FILE_MAP_WRITE|READ (0x6)`
  - view ptr → `[esi+8]` (bdll destination)
- `[esi+0x10] = CreateEventW(...)` — bdll-ready signal
- `[esi+0x14] = CreateEventW(...)` — bdll-ack signal

### Populate (decrypt) candidate

Highest-scoring populate function: **`0x004a9c20`** (1,544 insns, 17 reads of `[reg+8]`, arithmetic add/sub chain 4/8). No `rep movs`, no AES intrinsics, no `RtlDecompressBuffer*`. Inferred algorithm: **arithmetic (ADD/SUB chain)** — i.e. byte-stream transform with add/sub mask rather than block cipher.

Alternative candidates (scored): `0x00498254` (1,419 insns, score 37), `0x004246f0` itself (score 35 — the stager), `0x00497a80` (700 insns, score 23), `0x00485720`, `0x0042b9e0`, `0x00430bc0`.

CreateFileW call-site inventory (all 13):

| VA | enclosing fn |
|---|---|
| `0x0040d802` | `0x0040d7c0` |
| `0x0041af80` | `0x0041ae50` |
| `0x0041afda` | `0x0041ae50` |
| `0x00424a7b` | `0x004246f0` |
| `0x00424b61` | `0x004246f0` |
| `0x00424bb7` | `0x004246f0` |
| `0x00424c84` | `0x004246f0` |
| `0x00432a2d` | `0x004329c0` |
| `0x00432a61` | `0x004329c0` |
| `0x004809f5` | `0x00480940` (schannel CA-file reader) |
| `0x0049733e` | `0x00496e60` |
| `0x004ac32d` | `0x004abd50` |
| `0x004acc24` | `0x004ac820` (opens `CONOUT$`) |

ReadFile sites (6): `0x00432a9f`, `0x00480b04`, `0x0049660e`, `0x00496960`, `0x00496ae0`, `0x0049a8ca`.

---

## Broker handle source

**Broker VA**: `0x004d4660`  
**Semantic role**: `SERVICE_STATUS_HANDLE` (ADVAPI32)

Writer sequence inside `ServiceMain` (fn `0x0042b650`):

```
0x0042b680  push     0                       ; lpContext = NULL
0x0042b682  push     0x42c430                ; lpHandlerProc = HandlerEx fn
0x0042b687  push     0x4be14c                ; lpServiceName = L"EasyAntiCheat_EOS"
0x0042b68c  call     dword ptr [0x4cc218]    ; ADVAPI32!RegisterServiceCtrlHandlerExW
0x0042b692  mov      dword ptr [0x4d4660], eax   ; <-- BROKER WRITE
```

### SERVICE_STATUS field layout at `0x004d4670`

| Offset | Field | VA | Init value |
|---:|---|---|---|
| +0x00 | `dwServiceType` | `0x4d4670` | movsd from `0x4b1a40` (SERVICE_WIN32_OWN_PROCESS pattern) |
| +0x04 | `dwCurrentState` | `0x4d4674` | 1=STOPPED / 4=RUNNING (set at `0x42b728`) |
| +0x08 | `dwControlsAccepted` | `0x4d4678` | 1 (SERVICE_ACCEPT_STOP) |
| +0x0c | `dwWin32ExitCode` | `0x4d467c` | 0 / 0x42a (ERROR_SERVICE_SPECIFIC_ERROR) |
| +0x10 | `dwServiceSpecificExit` | `0x4d4680` | 0 or exception code |
| +0x14 | `dwCheckPoint` | `0x4d4684` | incremented via `[0x4d2290]++` |
| +0x18 | `dwWaitHint` | `0x4d4688` | `0x1388` ms (5000) at startup |

### Readers of broker `0x4d4660` (total 3)

| Reader VA | Encoding | Enclosing fn | Consumer |
|---|---|---|---|
| `0x0042b75f` | `push [broker]` | `0x0042b650` (ServiceMain) | `ADVAPI32!SetServiceStatus` `[0x4cc228]` |
| `0x0042b849` | `push [broker]` | `0x0042b650` | `ADVAPI32!SetServiceStatus` |
| `0x0042c480` | `push [broker]` | `0x0042c430` (HandlerEx) | `ADVAPI32!SetServiceStatus` |

**Verdict:** broker is exclusively an SCM status handle. Never passed to `Evt*`, `Crypt*`, `Reg*`, or `WinHttp*`. The handler proc at `0x0042c430` dispatches SCM control codes.

ServiceMain opcode semantics (via `ebx`/`argc`):
- `ebx == 2` → service-stop / update-status path
- `ebx == 3` → start-with-arg path (compares `esi[4]` against `0x4bd1b8` and `0x4bdcc8` strings)
- `ebx == 0x1388` (5000ms wait-hint) → pending state

Public event-emit entry: **`0x00425570`** — the single callee-wrapper around dispatcher `0x00413440`, invoked at `0x0042b770` from `ServiceMain`.

---

## Anticheat event names

Total unique `AntiCheat.*` telemetry events byte-extracted: **24**.

| Category | Count | Events |
|---|---:|---|
| `AntiCheat.Error.*` | 13 | `Bugcheck`, `BugcheckDetailed`, `GameApplicationError`, `GameException`, `GameHardError`, `GameTrust`, `IntegrityViolation`, `Launch`, `NetworkProtocol`, `ServiceUpdateFailed`, `Theia`, `Undefined`, `ValidateError` |
| `AntiCheat.Generic.*` | 1 | `TestValue` |
| `AntiCheat.Info.*` | 6 | `DriverInitResult`, `DriverInitTime`, `DriverUnloadDuration`, `SandboxEventInfoFile`, `SandboxInfo`, `SandboxProcess` |
| `AntiCheat.Warning.*` | 4 | `AbnormalShutdown`, `BadOSVersion`, `ChunkFailure`, `GameTerminationAbnormal` |

---

## Case ID → event map

Built by `svc_case_id_to_event.py`. Dispatcher at `0x00413440`, wrapped by fn `0x00425570` (called exactly once from inside the wrapper at `0x004267a8`).

### Case-table (compare-and-jump chain)

| case_id | `cmp eax, imm` je-target | first producer site | event |
|---:|---|---|---|
| 11 | `0x004136f6` | `0x004136ea` | `AntiCheat.*.TestValue (~)` |
| 12 | `0x00413678` | `0x00413664` | `AntiCheat.*.BugcheckDetailed (~)` |
| 5 | `0x0041378d` | `0x00413779` | `AntiCheat.*.AbnormalShutdown (~)` |
| 6 | `0x0041375a` | `0x00413751` | `AntiCheat.*.SandboxInfo (~)` |
| 17 | `0x0041370d` | `0x00413701` | `AntiCheat.*.BadOSVersion (~)` |
| 18 | `0x0041368f` | `0x00413683` | `AntiCheat.*.ValidateError (~)` |
| 2 | `0x00413659` | `0x0041364d` | `AntiCheat.*.GameTrust (~)` |
| 3 | `0x00413642` | `0x00413636` | `AntiCheat.*.Bugcheck (~)` |
| 14 | `0x00413724` | `0x00413718` | `AntiCheat.*.GameException (~)` |
| 15 | `0x004136a6` | `0x0041369a` | `AntiCheat.*.NetworkProtocol (~)` |
| 20 | `0x00413746` | `0x0041372f` | `AntiCheat.*.ServiceUpdateFailed (~)` |
| 21 | `0x004136bd` | `0x004136b1` | `AntiCheat.*.DriverInitTime (~)` |
| 8 | `0x004137ac` | `0x00413798` | `AntiCheat.*.IntegrityViolation (~)` |
| 9 | `0x0041376e` | `0x00413751` | `AntiCheat.*.SandboxInfo (~)` |
| 10 | `0x004136df` | `0x004136c8` | `AntiCheat.*.SandboxEventInfoFile (~)` |

### Wrapper callers (public entry to the 24-event emit path)

Total callers of `0x00425570`: **1**  
- caller VA `0x0042b770` — last push before call is `push dword ptr [0x4d4660]` @ `0x0042b75f` (non-imm → event-id trace needed)

---

## Full event schema

Byte-verified. Total unique AntiCheat.* / Value.* events byte-extracted: **24**.

### `AntiCheat.Error.*` (13)

| File offset | Event name | Full key |
|---|---|---|
| `0xafe4d` | `Bugcheck` | `AntiCheat.Error.Bugcheck` |
| `0xafe66` | `BugcheckDetailed` | `AntiCheat.Error.BugcheckDetailed` |
| `0xafea1` | `GameApplicationError` | `AntiCheat.Error.GameApplicationError` |
| `0xb004d` | `GameException` | `AntiCheat.Error.GameException` |
| `0xaff32` | `GameHardError` | `AntiCheat.Error.GameHardError` |
| `0xafe87` | `GameTrust` | `AntiCheat.Error.GameTrust` |
| `0xafec6` | `IntegrityViolation` | `AntiCheat.Error.IntegrityViolation` |
| `0xaff73` | `Launch` | `AntiCheat.Error.Launch` |
| `0xb006b` | `NetworkProtocol` | `AntiCheat.Error.NetworkProtocol` |
| `0xaffe7` | `ServiceUpdateFailed` | `AntiCheat.Error.ServiceUpdateFailed` |
| `0xb008b` | `Theia` | `AntiCheat.Error.Theia` |
| `0xb00fe` | `Undefined` | `AntiCheat.Error.Undefined` |
| `0xaffa9` | `ValidateError` | `AntiCheat.Error.ValidateError` |

### `AntiCheat.Generic.*` (1)

| File offset | Event name | Full key |
|---|---|---|
| `0xafe31` | `TestValue` | `AntiCheat.Generic.TestValue` |

### `AntiCheat.Info.*` (6)

| File offset | Event name | Full key |
|---|---|---|
| `0xaffc7` | `DriverInitResult` | `AntiCheat.Info.DriverInitResult` |
| `0xb000b` | `DriverInitTime` | `AntiCheat.Info.DriverInitTime` |
| `0xb0029` | `DriverUnloadDuration` | `AntiCheat.Info.DriverUnloadDuration` |
| `0xb00bc` | `SandboxEventInfoFile` | `AntiCheat.Info.SandboxEventInfoFile` |
| `0xb00a1` | `SandboxInfo` | `AntiCheat.Info.SandboxInfo` |
| `0xb00e0` | `SandboxProcess` | `AntiCheat.Info.SandboxProcess` |

### `AntiCheat.Warning.*` (4)

| File offset | Event name | Full key |
|---|---|---|
| `0xaff50` | `AbnormalShutdown` | `AntiCheat.Warning.AbnormalShutdown` |
| `0xaff8a` | `BadOSVersion` | `AntiCheat.Warning.BadOSVersion` |
| `0xafee9` | `ChunkFailure` | `AntiCheat.Warning.ChunkFailure` |
| `0xaff08` | `GameTerminationAbnormal` | `AntiCheat.Warning.GameTerminationAbnormal` |

Companion ErrRpt_* attestation/telemetry key names (used in persisted state + WER reports):

`ErrRpt_GameCrashCreateTime`, `ErrRpt_GameCrashExitStatus`, `ErrRpt_GameCrashExitTime`, `ErrRpt_GameCrashInfo01`, `ErrRpt_GameCrashInfo07`..`ErrRpt_GameCrashInfo14`, `ErrRpt_GameCrashPID`, `ErrRpt_GameCrashProductId`, `ErrRpt_GameState`, `ErrRpt_LastInitBuildId`, `ErrRpt_LastInitDeploymentId`, `ErrRpt_LastInitInfo1`, `ErrRpt_LastInitInfo2`, `ErrRpt_LastInitProductId`, `ErrRpt_LastInitSandboxId`, `ErrRpt_LastInitTime`, `ErrRpt_LastProductId`, `ErrRpt_LastUnloadDuration`, `ErrRpt_ServiceState`.

JSON payload field fragments embedded:

`"BuildId":`, `"BuildTime":"`, `"DeploymentId":"`, `"OSName":"`, `"OSVer":"`, `"ProductId":"`, `"SandboxId":"`, `"Source":"`.

---

## Event trigger full map

Dispatcher `0x00413440` + broker `0x004d4660`. Every writer of the broker is a detection trigger; the imm written is the case_id; the case_id resolves to an `AntiCheat.*` event name via the dispatcher's switch.

### Producer → case_id → event (22/24 resolved)

| Producer VA | case_id | Event | Binding |
|---|---:|---|---|
| `0x00413497` | 13 | `AntiCheat.*.DriverInitResult` | `cmp@0x413483 jne@0x413486 tgt=0x41348c [p1b-ft]` |
| `0x004134e6` | 7 | `AntiCheat.*.GameTerminationAbnormal` | `cmp@0x4134c7 jne@0x4134ca tgt=0x4134d0 [p1b-ft]` |
| `0x00413523` | 19 | `AntiCheat.*.Theia` | `cmp@0x41350d jne@0x413510 tgt=0x413516 [p1b-ft]` |
| `0x0041356b` | 4 | `AntiCheat.*.GameApplicationError` | `cmp@0x41354a jne@0x41354d tgt=0x413553 [p1b-ft]` |
| `0x0041359d` | 16 | `AntiCheat.*.DriverUnloadDuration` | `cmp@0x413589 jne@0x41358c tgt=0x413592 [p1b-ft]` |
| `0x004135da` | 22 | `AntiCheat.*.SandboxProcess` | `cmp@0x4135c6 jne@0x4135c9 tgt=0x4135cf [p1b-ft]` |
| `0x0041360e` | 10 | `AntiCheat.*.Launch` | `cmp@0x4135f8 jne@0x4135fb tgt=0x413601 [p1b-ft]` |
| `0x00413636` | 1 | `AntiCheat.*.Bugcheck` | `cmp@0x413622 jne@0x413625 tgt=0x41362b [p1b-ft]` |
| `0x0041364d` | 3 | `AntiCheat.*.GameTrust` | `cmp@0x413541 je@0x413544 tgt=0x413642 [p1]` |
| `0x00413664` | 2 | `AntiCheat.*.BugcheckDetailed` | `cmp@0x413538 je@0x41353b tgt=0x413659 [p1]` |
| `0x00413683` | 12 | `AntiCheat.*.ValidateError` | `cmp@0x41347a je@0x41347d tgt=0x413678 [p1]` |
| `0x0041369a` | 18 | `AntiCheat.*.NetworkProtocol` | `cmp@0x413504 je@0x413507 tgt=0x41368f [p1]` |
| `0x004136b1` | 15 | `AntiCheat.*.DriverInitTime` | `cmp@0x413580 je@0x413583 tgt=0x4136a6 [p1]` |
| `0x004136c8` | 21 | `AntiCheat.*.SandboxEventInfoFile` | `cmp@0x4135bd je@0x4135c0 tgt=0x4136bd [p1]` |
| `0x004136ea` | 10 | `AntiCheat.*.TestValue` | `cmp@0x4135f8 je@0x41361c tgt=0x4136df [p1]` |
| `0x00413701` | 11 | `AntiCheat.*.BadOSVersion` | `cmp@0x413471 je@0x413474 tgt=0x4136f6 [p1]` |
| `0x00413718` | 17 | `AntiCheat.*.GameException` | `cmp@0x4134fb je@0x4134fe tgt=0x41370d [p1]` |
| `0x0041372f` | 14 | `AntiCheat.*.ServiceUpdateFailed` | `cmp@0x413577 je@0x41357a tgt=0x413724 [p1]` |
| `0x00413751` | 20 | `AntiCheat.*.SandboxInfo` | `cmp@0x4135b4 je@0x4135b7 tgt=0x413746 [p1]` |
| `0x00413765` | 6 | `AntiCheat.*.ChunkFailure` | `cmp@0x4134be je@0x4134c1 tgt=0x41375a [p1]` |
| `0x00413779` | 9 | `AntiCheat.*.AbnormalShutdown` | `cmp@0x4135ef je@0x4135f2 tgt=0x41376e [p1]` |
| `0x00413798` | 5 | `AntiCheat.*.IntegrityViolation` | `cmp@0x4134b5 je@0x4134b8 tgt=0x41378d [p1]` |
| `0x004137b7` | 8 | `AntiCheat.*.GameHardError` | `cmp@0x4135e6 je@0x4135e9 tgt=0x4137ac [p1]` |
| `0x004137cb` | 13 | `AntiCheat.*.Undefined` | `cmp@0x413483 jne@0x413486 tgt=0x4137c0 [p1]` |

### All writes to broker `0x004d4660`

| Writer VA | Encoding | Enclosing fn |
|---|---|---|
| `0x0042b692` | `mov [broker], eax (A3 short)` | `0x0042b650` (ServiceMain — SCM status handle) |

Pointer-table entry holding fn `0x0042b650`: `0x004b19a4` (`.rdata`, inferred table head `0x004b1960`, slot offset `+0x44` / slot index 17).

---

## Crypto provider table

Function pointer table at `.rdata` VA `0x4b5780..0x4b5880`. svc's crypto operation vtable referencing Schannel, MD5, SHA-256, and Base64 alphabet.

### Table contents (byte-exact)

| Offset | Value | Meaning |
|---|---|---|
| `0x4b5780` | `0x14e` | Header marker (334 decimal) |
| `0x4b5788` | `0x8` | — |
| `0x4b578c` | `0x4c1268` | ptr → ASCII string `"schannel"` |
| `0x4b5790` | `0x6` | — |
| `0x4b5794` | `0x48` | 72 (block size?) |
| `0x4b5798` | `0x461d90` | success-check wrapper |
| `0x4b579c` | `0x461da0` | JMP thunk → `0x469950` |
| `0x4b57a0` | `0x461db0` | string formatter (format at `0x4c1274`) |
| `0x4b57a4` | `0x440cb0` | fn ptr |
| `0x4b57a8` | `0x461a40` | fn ptr |
| `0x4b57ac` | `0x461990` | array indexer (72-byte stride) |
| `0x4b57b0` | `0x461dd0` | CryptGenRandom entry |
| `0x4b57b4` | `0x440d40` | fn ptr |
| `0x4b57b8` | `0x461970` | fn ptr |
| `0x4b57bc` | `0x461950` | fn ptr |
| `0x4b57c0` | `0x461940` | 3-level dereference chain |
| `0x4b57c4` | `0x4619d0` | fn ptr |
| `0x4b57c8` | `0x439b50` | fn ptr |
| `0x4b57cc` | `0x461a00` | fn ptr |
| `0x4b57d0` | `0x440d00` | fn ptr |
| `0x4b57d4` | `0x440d00` | fn ptr (duplicate) |
| `0x4b57d8` | `0x43d9d0` | fn ptr |
| `0x4b57dc` | `0x440d40` | fn ptr |
| **`0x4b57e0`** | **`0x4618e0`** | **MD5 wrapper (CALG_MD5)** |
| **`0x4b57e4`** | **`0x461910`** | **SHA-256 wrapper (CALG_SHA_256)** |
| `0x4b57e8` | `0x465560` | MD5 acquire |
| `0x4b57ec` | `0x4655a0` | MD5 HashData wrapper |
| `0x4b57f0` | `0x4655c0` | MD5 GetHashValue wrapper |
| `0x4b57f4` | `0x8` | block size |
| `0x4b57f8` | `0x10` | **16 (MD5 output size)** |
| `0x4b57fc` | `0x465560` | MD5 acquire (dup) |
| `0x4b5800` | `0x4655a0` | MD5 HashData (dup) |
| `0x4b5804` | `0x4655c0` | MD5 GetHashValue (dup) |
| `0x4b5808` | `0x8` | 8 bytes |
| `0x4b580c` | `0x40` | 64 (block size) |
| `0x4b5810` | `0x10` | 16 (MD5 output again) |
| `0x4b5818` | ASCII | **Base64 alphabet start** |

### Base64 alphabet @ `0x4b5818`

```
ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/
```

Standard base64. Confirms svc performs base64 encode/decode for TCP/UDP transport payloads.

### Associated `.rdata` strings

- `"schannel"` @ `0x4c1268` — Windows SSPI Schannel provider name (SSPI/TLS handshakes)
- `"Kerberos"`, `"Negotiate"`, `"WDigest"` (other SSPI packages, also present)
- `"Microsoft Platform Crypto Provider"` @ `0x4bd3aa` — CNG platform provider (TPM-backed)
- `"Microsoft Unified Security Protocol Provider"` — Schannel CSP

### Sampled fn roles

`0x461d90` — success-check (neg/sbb/inc = boolean negate).  
`0x461da0` — JMP thunk to `0x469950`.  
`0x461db0` — printf-like format wrapper (format `0x4c1274`, `_snprintf` call `0x44af50`).  
`0x461990` — array-of-72-byte-structs indexed by arg (index+0x46, shl 4 = *16).  
`0x461940` — 3-level deref: `return eax[8][4]`.

---

## Crypt hash algorithms confirmed

Byte-verified by inspecting `CryptCreateHash` immediate operand.

### Confirmed: MD5 (CALG_MD5 = `0x00008003`)

Cluster at `0x465560..0x465614` — dedicated 4-fn MD5 path:

| VA | Role |
|---|---|
| `0x465560` | Acquire context + CreateHash (CALG_MD5 literal push) |
| `0x4655a0` | CryptHashData wrapper |
| `0x4655c0` | GetHashParam wrapper (16-byte check `cmp [ebp-4], 0x10`) |
| `0x465604` | CryptDestroyHash |
| `0x465614` | CryptReleaseContext |

Key disasm excerpt from `0x465585`:
```
0x465585: push 0x8003                   ; CALG_MD5
0x46558a: push [esi]                    ; hProv
0x46558c: call [0x4cc1b8]               ; CryptCreateHash(hProv, CALG_MD5, 0, 0, &hHash)
```

### Confirmed: SHA-256 (CALG_SHA_256 = `0x0000800c`)

SHA-256 wrapper `0x461910`:

```
0x461913: push 0x800c        ; CALG_SHA_256
0x461918: push 0x18          ; PROV_RSA_AES (24)
```

### MD5 wrapper `0x4618e0`

```
0x4618e3: push 0x8003        ; CALG_MD5
0x4618e8: push 1             ; PROV_RSA_FULL
```

### Generic parameterized hasher `0x465220`

Signature inferred:
```c
int svc_hash(const void* data, size_t data_len,
             DWORD algo, DWORD prov_type,
             void* out_hash, size_t* out_hash_size);
```

Arg order (via `ebp+N`):
- `[ebp+0x8]` — data
- `[ebp+0xc]` — data_len
- `[ebp+0x10]` — out_hash
- `[ebp+0x14]` — out_hash_size (in/out)
- `[ebp+0x18]` — provider_type
- `[ebp+0x1c]` — algo (CALG_*)

### Cluster 1 — CryptGenRandom `0x461dea`

| VA | API |
|---|---|
| `0x461dea` | CryptAcquireContextW |
| `0x461dfd` | CryptGenRandom |
| `0x461e0c` | CryptReleaseContext (success) |
| `0x461e1b` | CryptReleaseContext (failure) |

### CALG summary

| CALG | Value | Size | Usage |
|---|---|---:|---|
| CALG_MD5 | `0x00008003` | 16 | Fast hash (cluster 3 + generic wrapper) |
| CALG_SHA_256 | `0x0000800c` | 32 | SHA-256 wrapper (`0x461910` via generic hasher) |
| N/A (RNG) | — | — | CryptGenRandom nonces/salts |

### Provider types

| Provider | Value | Usage |
|---|---:|---|
| PROV_RSA_FULL | 1 | MD5 wrapper (legacy CSP) |
| PROV_RSA_AES | 24 (`0x18`) | SHA-256 wrapper (modern CSP) |

---

## Crypt hash clusters

Total CryptAPI direct call sites: **18**.

### Cluster 1 (4 calls) — CryptGenRandom path

| VA | API |
|---|---|
| `0x461dea` | CryptAcquireContextW |
| `0x461dfd` | CryptGenRandom |
| `0x461e0c` | CryptReleaseContext |
| `0x461e1b` | CryptReleaseContext |

### Cluster 2 (7 calls) — Generic parameterized hasher (fn `0x465220`)

| VA | API |
|---|---|
| `0x465267` | CryptAcquireContextW |
| `0x46527f` | CryptCreateHash |
| `0x465294` | CryptHashData |
| `0x4652ad` | CryptGetHashParam |
| `0x4652ca` | CryptGetHashParam |
| `0x4652d8` | CryptDestroyHash |
| `0x4652e8` | CryptReleaseContext |

### Cluster 3 (7 calls) — Dedicated MD5 path

| VA | API |
|---|---|
| `0x465573` | CryptAcquireContextW |
| `0x46558c` | CryptCreateHash (CALG_MD5) |
| `0x4655b1` | CryptHashData |
| `0x4655dc` | CryptGetHashParam |
| `0x4655f6` | CryptGetHashParam |
| `0x465604` | CryptDestroyHash |
| `0x465614` | CryptReleaseContext |

---

## Hash algos complete

Full CryptAPI hash sequence (generic hasher):

1. `CryptAcquireContextW(&hProv, NULL, NULL, prov_type, CRYPT_VERIFYCONTEXT)`
2. `CryptCreateHash(hProv, algo, 0, 0, &hHash)`
3. `CryptHashData(hHash, data, len, 0)`
4. `CryptGetHashParam(hHash, HP_HASHSIZE=4, &size, &four, 0)` — query
5. `CryptGetHashParam(hHash, HP_HASHVAL=2, buf, &size, 0)` — retrieve
6. `CryptDestroyHash(hHash)`
7. `CryptReleaseContext(hProv, 0)`

Summary of svc crypto capability:

- **MD5** (dedicated cluster at `0x465560`, size 16 bytes, via CALG_MD5 / PROV_RSA_FULL)
- **SHA-256** (wrapper `0x461910` via CALG_SHA_256 / PROV_RSA_AES)
- **Cryptographic random** (CryptGenRandom `0x461dea`)

**No SHA-1, no MD4, no custom hash via CryptAPI.** svc uses standard Microsoft CSP providers. SHA-1 is not imported statically. CNG (`NCrypt*`) provides key material handling (TPM-backed storage) only — see dynamic imports.

---

## Full import table

**Total: 245 imports from 9 DLLs**

| DLL | Count | IAT range |
|---|---:|---|
| `KERNEL32.dll` | 149 | `0x4cbf2c` – `0x4cc17c` |
| `ADVAPI32.dll` | 39 | `0x4cc198` – `0x4cc230` |
| `WS2_32.dll` | 25 | `0x4cc264` – `0x4cc2c4` |
| `CRYPT32.dll` | 15 | `0x4cc2cc` – `0x4cc304` |
| `tbs.dll` | 5 | `0x4cc30c` – `0x4cc31c` |
| `SHELL32.dll` | 4 | `0x4cc184` – `0x4cc190` |
| `ncrypt.dll` | 4 | `0x4cc238` – `0x4cc244` |
| `VERSION.dll` | 3 | `0x4cc24c` – `0x4cc254` |
| `ole32.dll` | 1 | `0x4cc25c` |

### ADVAPI32.dll (39 — service + crypto + registry + security)

IAT slots `0x4cc198`..`0x4cc230`: `BuildExplicitAccessWithNameW`, `ChangeServiceConfig2W`, `CloseServiceHandle`, `ControlService`, `ConvertStringSecurityDescriptorToSecurityDescriptorW`, `ConvertStringSidToSidW`, `CreateServiceW`, `CryptAcquireContextW`, `CryptCreateHash`, `CryptDestroyHash`, `CryptGenRandom`, `CryptGetHashParam`, `CryptHashData`, `CryptReleaseContext`, `DeleteService`, `GetSecurityDescriptorDacl`, `GetTokenInformation`, `InitializeSecurityDescriptor`, `LookupAccountSidW`, `OpenProcessToken`, `OpenSCManagerW`, `OpenServiceW`, `QueryServiceObjectSecurity`, `QueryServiceStatus`, `RegCloseKey`, `RegCreateKeyExW`, `RegDeleteKeyW`, `RegDeleteValueW`, `RegGetValueW`, `RegOpenKeyExW`, `RegQueryValueExW`, `RegSetValueExW`, `RegisterServiceCtrlHandlerExW`, `SetEntriesInAclW`, `SetSecurityDescriptorDacl`, `SetServiceObjectSecurity`, `SetServiceStatus`, `StartServiceCtrlDispatcherW`, `StartServiceW`.

### CRYPT32.dll (15 — cert chain + decode)

`CertAddCertificateContextToStore`, `CertCloseStore`, `CertCreateCertificateChainEngine`, `CertEnumCertificatesInStore`, `CertFindCertificateInStore`, `CertFindExtension`, `CertFreeCertificateChain`, `CertFreeCertificateChainEngine`, `CertFreeCertificateContext`, `CertGetCertificateChain`, `CertGetNameStringW`, `CertOpenStore`, `CryptDecodeObjectEx`, `CryptQueryObject`, `CryptStringToBinaryW`.

### WS2_32.dll (25 — TCP/UDP sockets)

`WSACleanup`, `WSAGetLastError`, `WSAIoctl`, `WSASetLastError`, `WSAStartup`, `__WSAFDIsSet`, `accept`, `bind`, `closesocket`, `connect`, `freeaddrinfo`, `getaddrinfo`, `getpeername`, `getsockname`, `getsockopt`, `htonl`, `htons`, `ioctlsocket`, `listen`, `ntohs`, `recv`, `select`, `send`, `setsockopt`, `socket`.

### ncrypt.dll (4 — CNG / TPM-backed key storage)

`NCryptExportKey`, `NCryptFreeObject`, `NCryptImportKey`, `NCryptOpenStorageProvider`.

### tbs.dll (5 — TPM Base Services)

`Tbsi_Context_Create`, `Tbsi_GetDeviceInfo`, `Tbsip_Cancel_Commands`, `Tbsip_Context_Close`, `Tbsip_Submit_Command`.

### VERSION.dll (3 — file version info)

`GetFileVersionInfoSizeW`, `GetFileVersionInfoW`, `VerQueryValueW`.

### SHELL32.dll (4 — shell/folder/elevation)

`SHFileOperationW`, `SHGetFolderPathW`, `SHGetKnownFolderPath`, `ShellExecuteExW`.

### ole32.dll (1)

`CoTaskMemFree`.

### KERNEL32.dll (149 — file/process/thread/sync/memory/time/etc.)

Full list stored at IAT `0x4cbf2c`..`0x4cc17c`. Notable: `CreateFileMappingW` `0x4cbf44`, `MapViewOfFile` `0x4cc0c4`, `UnmapViewOfFile` `0x4cc154`, `CreateFileW` `0x4cbf48`, `ReadFile` `0x4cc0f4`, `WriteFile` `0x4cc17c`, `CreateEventW` `0x4cbf40`, `SetEvent` `0x4cc110`, `ResetEvent` `0x4cc100`, `WaitForSingleObject` `0x4cc168`, `WaitForMultipleObjects` `0x4cc164`, `CreateThread` `0x4cbf4c`, `GetProcAddress` `0x4cc028`, `LoadLibraryW` `0x4cc0b8`, `LoadLibraryExW` `0x4cc0b4`, `LoadLibraryA` `0x4cc0b0`, `GetLastError` `0x4cc008`, `VirtualProtect` `0x4cc160`, `PeekNamedPipe` `0x4cc0dc`, `IsDebuggerPresent` `0x4cc080`, `RaiseException` `0x4cc0ec`, `UnhandledExceptionFilter` `0x4cc150`, `SetUnhandledExceptionFilter` `0x4cc124`, `TerminateProcess` `0x4cc138`, `ExitProcess` `0x4cbf6c`, `IsWow64Process` `0x4cc094`, `IsWow64Process2` `0x4cc090`, `K32EnumProcesses` `0x4cc098`, `K32GetModuleFileNameExW` `0x4cc09c`, `K32GetProcessImageFileNameW` `0x4cc0a0`, `OpenProcess` `0x4cc0d8`, `QueryPerformanceCounter` `0x4cc0e4`, `QueryPerformanceFrequency` `0x4cc0e8`, `SleepConditionVariableSRW` `0x4cc12c`, `VerifyVersionInfoW` `0x4cc15c`, `VerSetConditionMask` `0x4cc158`.

---

## Dynamic imports

- `GetProcAddress` IAT slot: `0x4cc028`
- GetProcAddress call sites: **40**
- Resolved (dll, api) pairs: **38**
- Unresolved call sites: 2 (`0x49fc13`, `0x4a9baa`)
- LoadLibrary* call sites: **15**

### Resolved dynamic-import table

| # | call_va | dll | api | storage_va | readers |
|---|---|---|---|---|---:|
| 1 | `0x4029e1` | winhttp | `WinHttpGetIEProxyConfigForCurrentUser` | — | 0 |
| 2 | `0x402a04` | winhttp | `WinHttpOpen` | — | 0 |
| 3 | `0x402a24` | winhttp | `WinHttpGetProxyForUrl` | — | 0 |
| 4 | `0x40993d` | dbgeng | `DebugCreate` | — | 0 |
| 5 | `0x409962` | ole32 | `CoInitializeEx` | — | 0 |
| 6 | `0x409977` | ole32 | `CoUninitialize` | — | 0 |
| 7 | `0x4171e3` | advapi32 | `RegOpenKeyExW` | `0x4d44a4` | 2 |
| 8 | `0x4172dd` | advapi32 | `RegCloseKey` | `0x4d44ac` | 2 |
| 9 | `0x417357` | advapi32 | `RegQueryValueExW` | `0x4d44c4` | 3 |
| 10 | `0x4175ef` | wintrust | `WinVerifyTrust` | `0x4d44dc` | 2 |
| 11 | `0x417608` | crypt32 | `CryptDecodeObject` | `0x4d4514` | 0 |
| 12 | `0x417621` | crypt32 | `CryptQueryObject` | `0x4d44f0` | 1 |
| 13 | `0x41763a` | crypt32 | `CryptMsgGetParam` | `0x4d44f4` | 2 |
| 14 | `0x417653` | crypt32 | `CertEnumCertificatesInStore` | `0x4d450c` | 0 |
| 15 | `0x41766c` | crypt32 | `CertFindCertificateInStore` | `0x4d44f8` | 1 |
| 16 | `0x417685` | crypt32 | `CertGetNameStringW` | `0x4d44ec` | 3 |
| 17 | `0x41769e` | crypt32 | `CertFreeCertificateContext` | `0x4d44fc` | 1 |
| 18 | `0x4176b7` | crypt32 | `CertOpenSystemStoreW` | `0x4d4508` | 0 |
| 19 | `0x4176cc` | crypt32 | `CertCloseStore` | `0x4d4500` | 1 |
| 20 | `0x4176e1` | crypt32 | `CryptMsgClose` | `0x4d4504` | 1 |
| 21 | `0x4176f6` | wintrust | `WTHelperProvDataFromStateData` | `0x4d44e0` | 1 |
| 22 | `0x41770b` | wintrust | `WTHelperGetProvSignerFromChain` | `0x4d44e4` | 1 |
| 23 | `0x417720` | wintrust | `WTHelperGetProvCertFromChain` | `0x4d44e8` | 1 |
| 24 | `0x418acf` | wevtapi | `EvtClose` | — | 0 |
| 25 | `0x418ae3` | wevtapi | `EvtNext` | — | 0 |
| 26 | `0x418af7` | wevtapi | `EvtQuery` | — | 0 |
| 27 | `0x418b0b` | wevtapi | `EvtRender` | — | 0 |
| 28 | `0x418b1f` | wevtapi | `EvtCreateRenderContext` | — | 0 |
| 29 | `0x424030` | tbs | `Tbsi_GetDeviceInfo` | — | 0 |
| 30 | `0x4240ae` | tpmcoreprovisioning | `TpmRetrieveEkCertificate` | — | 0 |
| 31 | `0x44a4ce` | iphlpapi | `if_nametoindex` | — | 0 |
| 32 | `0x44a6b3` | kernel32 | `LoadLibraryExW` | — | 0 |
| 33 | `0x44a706` | kernel32 | `AddDllDirectory` | — | 0 |
| 34 | `0x463a88` | ntdll | `wine_get_version` | — | 0 |
| 35 | `0x46991e` | secur32 | `InitSecurityInterfaceW` | — | 0 |
| 36 | `0x47d0d4` | kernel32 | `GetSystemTimePreciseAsFileTime` | `0x4d50b8` | 0 |
| 37 | `0x47d0e5` | kernel32 | `GetTempPath2W` | `0x4d50bc` | 0 |
| 38 | `0x49277b` | mscoree | `CorExitProcess` | — | 0 |

### LoadLibrary targets

| VA | API | Library |
|---|---|---|
| `0x402997` | LoadLibraryA | `winhttp.dll` |
| `0x40992b` | LoadLibraryW | `dbgeng.dll` |
| `0x40994f` | LoadLibraryW | `ole32.dll` |
| `0x417254` | LoadLibraryW | `advapi32.dll` |
| `0x4175aa` | LoadLibraryW | `?` |
| `0x4175cc` | LoadLibraryW | `?` |
| `0x418abd` | LoadLibraryW | `Wevtapi.dll` |
| `0x42400c` | LoadLibraryW | `tbs.dll` |
| `0x42408a` | LoadLibraryW | `TpmCoreProvisioning.dll` |
| `0x44a6ed` | LoadLibraryW | `?` |
| `0x44a7ed` | LoadLibraryW | `?` |
| `0x49fb02` | LoadLibraryExW | `?` |
| `0x49fb4a` | LoadLibraryExW | `?` |
| `0x4a9adf` | LoadLibraryExW | `?` |
| `0x4a9b11` | LoadLibraryExW | `?` |

Unique DLLs explicitly LoadLibrary'd: `winhttp.dll`, `dbgeng.dll`, `ole32.dll`, `advapi32.dll`, `wevtapi.dll`, `tbs.dll`, `tpmcoreprovisioning.dll`.

### Capability summary (dyn-imports)

| Capability | APIs |
|---|---|
| Cert* (6) | `CertCloseStore`, `CertEnumCertificatesInStore`, `CertFindCertificateInStore`, `CertFreeCertificateContext`, `CertGetNameStringW`, `CertOpenSystemStoreW` |
| WinVerifyTrust/WinTrust (4) | `WTHelperGetProvCertFromChain`, `WTHelperGetProvSignerFromChain`, `WTHelperProvDataFromStateData`, `WinVerifyTrust` |
| Crypt* (4) | `CryptDecodeObject`, `CryptMsgClose`, `CryptMsgGetParam`, `CryptQueryObject` |
| Networking (3) | `WinHttpGetIEProxyConfigForCurrentUser`, `WinHttpGetProxyForUrl`, `WinHttpOpen` |
| Registry (3) | `RegCloseKey`, `RegOpenKeyExW`, `RegQueryValueExW` |
| WMI / COM (2) | `CoInitializeEx`, `CoUninitialize` |
| TPM / TBS (2) | `Tbsi_GetDeviceInfo`, `TpmRetrieveEkCertificate` |
| Time / tempdir (2) | `GetSystemTimePreciseAsFileTime`, `GetTempPath2W` |
| Wevtapi (5) | `EvtClose`, `EvtNext`, `EvtQuery`, `EvtRender`, `EvtCreateRenderContext` — reads Windows Event Log via XPath query strings embedded in `.rdata` |

The Wevtapi path is bound to the embedded XPath template `<QueryList><Query Path='{{0}}'><Select>{{1}}</Select></Query></QueryList>` and the fragment strings `and Event/System/EventID=`, `and Event/System/Provider[@EventSourceName='`, `and Event/System/Provider[@Name='`, `Event/System/TimeCreated[timediff(@SystemTime) <= `.

---

## IAT by category

Per-category call-site inventory (fns that reach each IAT API via thunk + direct `call [IAT]`).

### Error (4 imports, 92 calling fns)

- `KERNEL32.dll!GetLastError` — 79 callers
- `KERNEL32.dll!SetLastError` — 10 callers
- `KERNEL32.dll!IsDebuggerPresent` — 2 callers (`0x46a4ae`, `0x495f33`)
- `KERNEL32.dll!FormatMessageA` — 1 caller (`0x4387c0`)

### File (26 imports, 79 calling fns)

Top: `CreateFileW` 13 callers, `SetFileAttributesW` 8, `WriteFile` 7, `GetFileAttributesW` 5, `GetModuleFileNameW` 5, `DeleteFileW` 5, `ReadFile` 5, `GetFileType` 4, `GetSystemTimeAsFileTime` 3, `GetFileInformationByHandle` 3, `FindFirstFileW` 2, `FileTimeToSystemTime` 2, `MoveFileExA` 2, `GetFileSizeEx` 2, `SetFilePointerEx` 2, `UnmapViewOfFile` 1, `CreateFileMappingW` 1 (`0x4243c6`), `MapViewOfFile` 1 (`0x424423`), `MoveFileW` 1, `MoveFileExW` 1, `GetFileAttributesExW` 1, `FindFirstFileExW` 1, `FindNextFileW` 1, `FlushFileBuffers` 1, `SetEndOfFile` 1, `GetFileTime` 1.

### Winsock (24 imports, 66 calling fns)

`WSAGetLastError` 12, `closesocket` 6, `recv` 5, `setsockopt` 5, `htons` 4, `send` 3, `WSASetLastError` 3, `ntohs` 3, `getsockname` 3, `socket` 3, `getsockopt` 2, `WSAIoctl` 2, `connect` 2, `bind` 2, `select` 2, plus 1-caller: `getpeername`, `WSACleanup`, `WSAStartup`, `accept`, `htonl`, `listen`, `ioctlsocket`, `freeaddrinfo`, `getaddrinfo`.

### Module (8 imports, 46 calling fns)

`GetProcAddress` 16, `FreeLibrary` 14, `LoadLibraryW` 6, `GetModuleHandleW` 4, `GetModuleHandleExW` 2, `LoadLibraryExW` 2, `LoadLibraryA` 1, `GetModuleHandleA` 1.

### String/Locale (15 imports, 41 calling fns)

`MultiByteToWideChar` 7, `GetLocaleInfoW` 7, `WideCharToMultiByte` 5, `GetStringTypeW` 4, `EnumSystemLocalesW` 4, `LCMapStringEx` 3, `CompareStringEx` 2, `IsValidLocale` 2, `ExpandEnvironmentStringsW` 1, `CertGetNameStringW` 1, `GetLocaleInfoEx` 1, `CompareStringW` 1, `LCMapStringW` 1, `GetEnvironmentStringsW` 1, `FreeEnvironmentStringsW` 1.

### Thread (11 imports, 38 calling fns)

`EnterCriticalSection` 9, `LeaveCriticalSection` 9, `DeleteCriticalSection` 8, `CreateThread` 3, `InitializeCriticalSectionEx` 2, `ExitThread` 2, `InitializeCriticalSection` 1, `TerminateThread` 1 (`0x432194`), `GetCurrentThreadId` 1, `FreeLibraryAndExitThread` 1, `InitializeCriticalSectionAndSpinCount` 1.

### Process (10 imports, 34 calling fns)

`GetCurrentProcess` 8, `IsProcessorFeaturePresent` 7, `TerminateProcess` 4, `OpenProcess` 4, `GetCurrentProcessId` 3, `GetProcessHeap` 3, `OpenProcessToken` 2, `IsWow64Process2` 1, `GetExitCodeProcess` 1, `ExitProcess` 1.

### Service (11 imports, 24 calling fns)

`CloseServiceHandle` 8 (`0x41b106, 0x41eea8, 0x4241e6, 0x42876b, 0x430bc6, 0x430f06, 0x430f7f, 0x4315bf`), `OpenServiceW` 3 (`0x430bc6, 0x430f06, 0x431306`), `CreateServiceW` 2 (`0x41ed00, 0x428513`), `DeleteService` 2 (`0x42876b, 0x431186`), `SetServiceStatus` 2 (`0x42b656, 0x42c430`), `QueryServiceObjectSecurity` 2 (`0x431306, 0x4315bf`), `ChangeServiceConfig2W` 1 (`0x41ee81`), `StartServiceW` 1 (`0x428513`), `QueryServiceStatus` 1 (`0x430d1c`), `ControlService` 1 (`0x431186`), `SetServiceObjectSecurity` 1 (`0x43173b`).

### Registry (9 imports, 24 calling fns)

`RegCloseKey` 8, `RegOpenKeyExW` 6, `RegCreateKeyExW` 2, `RegQueryValueExW` 2, `RegDeleteKeyW` 2, `RegDeleteValueW` 1, `RegSetValueExW` 1, `RegisterServiceCtrlHandlerExW` 1 (`0x42b656`), `RegGetValueW` 1 (`0x432b6f`).

### Crypto (9 imports, 17 calling fns)

`CryptAcquireContextW` 3 (`0x461dd0, 0x465223, 0x465560`), `CryptReleaseContext` 3 (`0x461dd0, 0x465223, 0x4655c0`), `CryptCreateHash` 2 (`0x465223, 0x465560`), `CryptDestroyHash` 2 (`0x465223, 0x4655c0`), `CryptGetHashParam` 2 (`0x465223, 0x4655c0`), `CryptHashData` 2 (`0x465223, 0x4655a0`), `CryptGenRandom` 1 (`0x461dd0`), `CryptStringToBinaryW` 1 (`0x4639dc`), `CryptDecodeObjectEx` 1 (`0x480d8c`).

### Wait/Event (6 imports, 16 calling fns)

`WaitForSingleObject` 5 (`0x413d70, 0x413ea0, 0x41ca29, 0x423d36, 0x432194`), `CreateEventW` 3 (`0x413d14, 0x424385, 0x424423`), `SetEvent` 3 (`0x413d50, 0x424507, 0x424c62`), `WaitForMultipleObjects` 3 (`0x424526, 0x42541b, 0x425498`), `ResetEvent` 1 (`0x413d60`), `WaitForSingleObjectEx` 1 (`0x4618b3`).

### Memory (5 imports, 9 calling fns)

`HeapAlloc` 3 (`0x4315bf, 0x49ece2, 0x4a08f2`), `HeapFree` 2, `VirtualProtect` 2 (`0x49f5c2, 0x49fb5d`), `HeapReAlloc` 1, `HeapSize` 1.

### Time (5 imports, 5 calling fns)

`GetSystemTime` 1, `GetTickCount` 1 (`0x453f93`), `SystemTimeToTzSpecificLocalTime` 1, `GetTimeFormatW` 1, `GetTimeZoneInformation` 1.

---

## IAT thunk callers

svc uses IAT thunks (`FF 25 [IAT]` pattern), not pure direct `call [IAT]`. 25 IAT thunks total, 19 imports with >=1 caller via thunk.

### Top thunk-based imports

| Thunk | Callers |
|---|---|
| `WS2_32.dll!__WSAFDIsSet` | 9: `0x45da62, 0x45da7b, 0x45da94, 0x45daa8, 0x45dac1, 0x45dad5, 0x45ddbc, 0x45ddd2, 0x45dde9` |
| `ncrypt.dll!NCryptFreeObject` | 5: `0x425186, 0x425225, 0x42522d, 0x42539a, 0x4253a2` |
| `ncrypt.dll!NCryptExportKey` | 2: `0x4251b4, 0x42520d` |
| `KERNEL32.dll!K32GetProcessImageFileNameW` | 2: `0x42542a, 0x42847c` |
| `VERSION.dll!VerQueryValueW` | 2: `0x42a356, 0x42a39d` |
| `SHELL32.dll!SHGetKnownFolderPath` | 2: `0x431a7a, 0x431dea` |
| `tbs.dll!Tbsip_Context_Close` | 2: `0x433b66, 0x433c7a` |
| `ADVAPI32.dll!ConvertStringSecurityDescriptorToSecurityDescriptorW` | 1 (`0x4243f1`) |
| `ncrypt.dll!NCryptOpenStorageProvider` | 1 (`0x425113`) |
| `ncrypt.dll!NCryptImportKey` | 1 (`0x425178`) |
| `KERNEL32.dll!K32EnumProcesses` | 1 (`0x428414`) |
| `VERSION.dll!GetFileVersionInfoSizeW` | 1 (`0x42a302`) |
| `VERSION.dll!GetFileVersionInfoW` | 1 (`0x42a32d`) |
| `ADVAPI32.dll!ConvertStringSidToSidW` | 1 (`0x43140b`) |
| `KERNEL32.dll!K32GetModuleFileNameExW` | 1 (`0x4328c1`) |
| `tbs.dll!Tbsip_Submit_Command` | 1 (`0x433af2`) |
| `tbs.dll!Tbsip_Cancel_Commands` | 1 (`0x433b87`) |
| `tbs.dll!Tbsi_Context_Create` | 1 (`0x433c3f`) |
| `tbs.dll!Tbsi_GetDeviceInfo` | 1 (`0x433c52`) |

---

## IAT → fn map

**364 functions** use at least one of the 245 IAT imports. The map is sorted by caller count — most-used imports first. Highlights:

| API | Caller count | Sample sites |
|---|---:|---|
| `KERNEL32.dll!GetLastError` | 79 | `0x41978e, 0x419a96, 0x419cd4, 0x419efa, 0x41b106, 0x41bb76, 0x41bfe3, 0x41c934, 0x41ca29, 0x41e639, 0x41eef9, 0x424a59, 0x424b3f, 0x424b95, 0x424c62` + 64 |
| `KERNEL32.dll!CloseHandle` | 26 | `0x40d7e0, 0x413d40, 0x413e20, 0x413ea0, 0x41aa4c, 0x41af5e, 0x41afb8, 0x41c834, 0x41ca29, 0x4241e6, 0x424b95, 0x424c62, 0x425498, 0x432194, 0x4327b1` + 11 |
| `KERNEL32.dll!GetProcAddress` | 16 | `0x402956, 0x409920, 0x417193, 0x417293, 0x417313, 0x417546, 0x418a9f, 0x423fd6, 0x44a453, 0x44a690, 0x4639dc, 0x4698e0, 0x47d099, 0x492736, 0x49fb5d, 0x4a9b1d` |
| `KERNEL32.dll!FreeLibrary` | 14 | `0x4011a0, 0x409049, 0x409920, 0x40a1d0, 0x40a60a, 0x4189d0, 0x423fd6, 0x424101, 0x4698e0, 0x4925a6, 0x492736, 0x49f5f2, 0x49fb5d, 0x4a9b1d` |
| `KERNEL32.dll!CreateFileW` | 13 | (see BDLL section) |
| `WS2_32.dll!WSAGetLastError` | 12 | — |
| `KERNEL32.dll!Sleep` | 10 | `0x41aa4c, 0x41b106, 0x41e639, 0x424526, 0x424a59, 0x424b3f, 0x4253c0, 0x430d1c, 0x45de20, 0x4610e2` |
| `KERNEL32.dll!SetLastError` | 10 | `0x437ce7, 0x437da1, 0x438251, 0x489182, 0x489246, 0x4960f3, 0x49daa5, 0x49db43, 0x49ef9b, 0x49f242` |
| `KERNEL32.dll!EnterCriticalSection` | 9 | — |
| `KERNEL32.dll!LeaveCriticalSection` | 9 | — |
| `ADVAPI32.dll!CloseServiceHandle` | 8 | — |
| `KERNEL32.dll!GetCurrentProcess` | 8 | — |
| `ADVAPI32.dll!RegCloseKey` | 8 | — |
| `KERNEL32.dll!SetFileAttributesW` | 8 | — |
| `KERNEL32.dll!DeleteCriticalSection` | 8 | — |
| `KERNEL32.dll!WriteFile` | 7 | — |
| `KERNEL32.dll!IsProcessorFeaturePresent` | 7 | — |
| `KERNEL32.dll!MultiByteToWideChar` | 7 | — |
| `KERNEL32.dll!GetLocaleInfoW` | 7 | — |
| `KERNEL32.dll!LoadLibraryW` | 6 | — |
| `ADVAPI32.dll!RegOpenKeyExW` | 6 | — |
| `WS2_32.dll!closesocket` | 6 | — |

---

## Imports by category

245 imports classified by functional category:

| Category | Count | Sample |
|---|---:|---|
| other | 131 | kernel32 locale + heap, advapi32 ACL + token + SID, crypt32 cert chain, tbs, version, shell32, ws2_32 utility (htonl, htons, ntohs, freeaddrinfo, getpeername) |
| network | 17 | `ws2_32!WSACleanup`, `WSAGetLastError`, `WSAIoctl`, `WSASetLastError`, `WSAStartup`, `__WSAFDIsSet`, `accept`, `bind`, `closesocket`, `connect`, `getaddrinfo`, `ioctlsocket`, `listen`, `recv`, `select`, `send`, `socket` |
| service_mgmt | 14 | `advapi32!ChangeServiceConfig2W`, `CloseServiceHandle`, `ControlService`, `CreateServiceW`, `DeleteService`, `OpenSCManagerW`, `OpenServiceW`, `QueryServiceObjectSecurity`, `QueryServiceStatus`, `RegisterServiceCtrlHandlerExW`, `SetServiceObjectSecurity`, `SetServiceStatus`, `StartServiceCtrlDispatcherW`, `StartServiceW` |
| crypto | 14 | `advapi32!CryptAcquireContextW`, `CryptCreateHash`, `CryptDestroyHash`, `CryptGenRandom`, `CryptGetHashParam`, `CryptHashData`, `CryptReleaseContext`, `crypt32!CryptDecodeObjectEx`, `CryptQueryObject`, `CryptStringToBinaryW`, `ncrypt!NCryptExportKey`, `NCryptFreeObject`, `NCryptImportKey`, `NCryptOpenStorageProvider` |
| file_io | 13 | `kernel32!CloseHandle`, `CreateFileMappingW`, `CreateFileW`, `DeleteFileW`, `FindFirstFileExW`, `FindFirstFileW`, `FindNextFileW`, `GetFileAttributesExW`, `GetFileAttributesW`, `GetFileSizeEx`, `ReadFile`, `SetFilePointerEx`, `WriteFile` |
| sync | 12 | `kernel32!CreateEventW`, `DeleteCriticalSection`, `EnterCriticalSection`, `InitializeCriticalSection`, `InitializeCriticalSectionAndSpinCount`, `InitializeCriticalSectionEx`, `LeaveCriticalSection`, `ResetEvent`, `SetEvent`, `WaitForMultipleObjects`, `WaitForSingleObject`, `WaitForSingleObjectEx` |
| thread | 9 | `CreateThread`, `ExitThread`, `FreeLibraryAndExitThread`, `GetCurrentThreadId`, `TerminateThread`, `TlsAlloc`, `TlsFree`, `TlsGetValue`, `TlsSetValue` |
| process | 9 | `advapi32!OpenProcessToken`, `ExitProcess`, `GetCurrentProcess`, `GetCurrentProcessId`, `GetExitCodeProcess`, `IsWow64Process`, `IsWow64Process2`, `OpenProcess`, `TerminateProcess` |
| time | 8 | `GetSystemTime`, `GetSystemTimeAsFileTime`, `GetTickCount`, `QueryPerformanceCounter`, `QueryPerformanceFrequency`, `Sleep`, `SleepConditionVariableSRW`, `SleepEx` |
| registry | 7 | `advapi32!RegCloseKey`, `RegCreateKeyExW`, `RegDeleteKeyW`, `RegDeleteValueW`, `RegOpenKeyExW`, `RegQueryValueExW`, `RegSetValueExW` |
| memory | 6 | `GlobalFree`, `HeapAlloc`, `HeapFree`, `LocalAlloc`, `LocalFree`, `VirtualProtect` |
| security | 3 | `advapi32!GetTokenInformation`, `InitializeSecurityDescriptor`, `SetSecurityDescriptorDacl` |
| string | 2 | `MultiByteToWideChar`, `WideCharToMultiByte` |

No `CreateNamedPipe*` / `ConnectNamedPipe` / `ReadFileEx` is imported in the IAT; `PeekNamedPipe` IS imported (`0x4cc0dc`). Named-pipe usage in svc flows through `CreateFileW` (client-side) and `ReadFile`/`WriteFile` with the named-pipe filename (likely dynamic — not a `.rdata` literal in this stage).

---

## Functions by capability

Per-category function inventory from the capability roll-up:

### Winsock-net-io (35 functions)

`0x438cb0, 0x43937b, 0x43a263, 0x43dd7a, 0x43df93, 0x43e0f3, 0x447db0, 0x447e03, 0x447ef3, 0x44817b, 0x448782, 0x448d80, 0x448e23, 0x448ec3, 0x4491e0, 0x449292, 0x449463, 0x4494d3, 0x4495d2, 0x449967, 0x44a123, 0x44a453, 0x4547f0, 0x45a4e3, 0x45c0d3, 0x45c480, 0x45d7a3, 0x45db03, 0x45de20, 0x461199, 0x461393, 0x4624f3, 0x46501a, 0x47e643, 0x47f69f`

### TLS-cert (12 functions)

`0x44a589, 0x461dd0, 0x462783, 0x4639dc, 0x464bc7, 0x464c83, 0x465223, 0x465560, 0x4655a0, 0x4655c0, 0x4804e9, 0x480d8c`

### Registry (11 functions)

`0x41f44e, 0x4251e2, 0x428ba4, 0x42c7fc, 0x42cce9, 0x42d506, 0x42d641, 0x42d7d5, 0x42d821, 0x42d9aa, 0x432b6f`

### Process-manipulation (10 functions)

`0x41aa4c, 0x41c834, 0x4242c0, 0x424350, 0x424526, 0x432194, 0x432876, 0x46025b, 0x4927b8, 0x495efa`

### Service (8 functions)

`0x41b106, 0x41ed00, 0x4284d6, 0x428513, 0x430bc6, 0x430f06, 0x431186, 0x431306`

### Crypto (4 functions)

`0x461dd0, 0x465223, 0x465560, 0x4655a0`

---

## API-using fns

**364 functions** directly call one of the 245 IAT imports (full enumerated list in the source). Representative span across `.text` VAs:

`0x4011a0, 0x402956, 0x4046a4, 0x407a09, 0x409049, 0x409920, 0x40a1d0, 0x40a60a, 0x40d5f4, 0x40d660, 0x40d6e6, 0x40d7e0, 0x40d846, 0x413d14, 0x413d40, 0x413d50, 0x413d60, 0x413d70, 0x413d90, 0x413db0, 0x413dc0, 0x413de0, 0x413e20, 0x413ea0, 0x4140a6, 0x414c42, 0x414de0, 0x416c76, 0x416d16, 0x417193, 0x417223, 0x417293, 0x417313, 0x417546, 0x4177a1, 0x4178ad, 0x417f53, 0x4189d0, 0x418a9f, 0x41978e, 0x419a96, 0x419cd4, 0x419efa, 0x41aa4c, 0x41aeb2, 0x41af5e, 0x41afb8, 0x41b106, 0x41bb76, 0x41bfe3, 0x41c834, 0x41c8c6, 0x41c934, 0x41ca29, 0x41cc36, 0x41e566, 0x41e639, 0x41ed00, 0x41ee81, 0x41eea8, 0x41eef9, 0x41f44e, 0x41f566, 0x41f5ef, 0x41f9ae, 0x423d36, 0x423fd6, 0x424101, 0x4241e6, 0x4242c0, 0x424350, 0x424385, 0x4243c6, 0x424423, 0x424507, 0x424526, 0x4249ff, 0x424a59, 0x424b3f, 0x424b95, 0x424c62, 0x4251e2, 0x4253c0, 0x42541b, 0x425498, 0x4284d6, 0x428513, 0x42876b, 0x428ba4, 0x42a1c6, 0x42a73d, 0x42a9a2, 0x42b656, 0x42c430, 0x42c762, 0x42c7fc, 0x42cce9, 0x42ce07, 0x42d506, 0x42d601, 0x42d641, 0x42d7d5, 0x42d821, 0x42d9aa, 0x430bc6, 0x430d1c, 0x430f06, 0x430f7f, 0x431186, 0x431306, 0x431470, 0x43150d, 0x4315bf, 0x43173b, 0x431b6d, 0x431bb2, 0x431be0, 0x431bf6, 0x431c14, 0x431edd, 0x431f56, 0x432194, 0x4327b1, 0x432811, 0x432876, 0x4328f0, 0x432970, 0x4329c0, 0x432a0b, 0x432a3f, 0x432a7c, 0x432abd, 0x432b00, 0x432b6f, 0x437c83, 0x437ce7, 0x437d73, 0x437da1, 0x437e03, 0x438251, 0x4387c0, 0x438cb0, 0x43937b, 0x43a263, 0x43db3a, 0x43dd7a, 0x43df93, 0x43e000, 0x43e0f3, 0x447db0, ... , 0x4ad2c7, 0x4ad515, 0x4ad808`

---

## Heavy indirect fns

76 functions have >5 indirect calls (i.e. `call reg` / `call [reg]` / `call [disp]` — vtable or function-pointer-table dispatch). Top entries:

| Function VA | Size (B) | Indirect | Direct |
|---|---:|---:|---:|
| `0x47f69f` | 2907 | 50 | 38 |
| `0x4431b0` | 1104 | 30 | 4 |
| `0x469196` | 1258 | 23 | 17 |
| `0x4639dc` | 2612 | 22 | 51 |
| `0x446390` | 1008 | 20 | 5 |
| `0x44b8dd` | 3120 | 20 | 7 |
| `0x417546` | 554 | 17 | 4 |
| `0x43173b` | 719 | 17 | 16 |
| `0x45a4e3` | 509 | 15 | 4 |
| `0x445597` | 937 | 13 | 9 |
| `0x4814e3` | 1261 | 13 | 35 |
| `0x402106` | 2052 | 12 | 38 |
| `0x409049` | 1274 | 12 | 8 |
| `0x44a690` | 416 | 12 | 1 |
| `0x4669b0` | 288 | 12 | 0 |
| `0x46e528` | 3152 | 12 | 78 |
| `0x472ff8` | 3152 | 12 | 78 |
| `0x43b910` | 2514 | 11 | 43 |
| `0x455ed9` | 3571 | 11 | 76 |
| `0x46627f` | 1340 | 11 | 14 |
| `0x46763d` | 931 | 11 | 18 |
| `0x4701a5` | 1611 | 11 | 56 |
| `0x474c3d` | 1603 | 11 | 56 |
| `0x441c03` | 1069 | 10 | 14 |
| `0x449967` | 1417 | 10 | 30 |
| `0x465b50` | 400 | 10 | 1 |
| `0x47f0c3` | 1149 | 10 | 17 |
| `0x432194` | 1083 | 9 | 9 |
| `0x43cdf0` | 208 | 9 | 0 |
| `0x43d430` | 400 | 9 | 1 |
| `0x461199` | 503 | 9 | 2 |
| `0x4801fa` | 582 | 9 | 12 |
| `0x402956` | 362 | 8 | 4 |
| `0x423fd6` | 299 | 8 | 0 |
| `0x4241e6` | 218 | 8 | 1 |
| `0x4315bf` | 380 | 8 | 4 |
| `0x43c64c` | 308 | 8 | 2 |
| `0x43e0f3` | 237 | 8 | 4 |
| `0x440e97` | 441 | 8 | 0 |
| `0x441050` | 256 | 8 | 0 |
| `0x442870` | 442 | 8 | 9 |
| `0x442e53` | 573 | 8 | 5 |
| `0x4437b0` | 320 | 8 | 1 |
| `0x4459da` | 630 | 8 | 5 |
| `0x461a5a` | 854 | 8 | 17 |
| `0x464413` | 1597 | 8 | 25 |
| `0x467c40` | 1280 | 8 | 17 |

`0x47f69f` (50 indirect, 2.9 KiB) is the heaviest indirect-call fn — likely the core libcurl easy-handle operation dispatcher given its use of ws2_32 htons/ntohs and the surrounding libcurl strings (`curl_easy_setopt failed! Option: %i ErrCode: %i ErrStr: %s.`).

---

## 1,341 functions semantic + manual interpretations summary

### Semantic class distribution (byte-verified)

| Class | Count | % |
|---|---:|---:|
| LOGIC_INTERNAL | 631 | 47.1% |
| HELPER_SMALL | 438 | 32.7% |
| STUB_THUNK | 101 | 7.5% |
| ERROR | 28 | 2.1% |
| NETWORK | 27 | 2.0% |
| MODULE | 21 | 1.6% |
| FILE_IO | 21 | 1.6% |
| THREAD | 13 | 1.0% |
| PROCESS | 11 | 0.8% |
| REGISTRY | 9 | 0.7% |
| TIMING | 8 | 0.6% |
| STRING_FORMAT | 7 | 0.5% |
| SCM | 7 | 0.5% |
| CRYPTO | 7 | 0.5% |
| MEMORY_ALLOC | 5 | 0.4% |
| SYNC | 4 | 0.3% |
| TPM | 3 | 0.2% |

### Representative tagged fns (early address range)

| VA | Insns | Class | First 3 API calls |
|---|---:|---|---|
| `0x402950` | 116 | MODULE | `kernel32!LoadLibraryA, GetProcAddress, GetProcAddress` |
| `0x403cb0` | 858 | MEMORY_ALLOC | `kernel32!GlobalFree, GlobalFree` |
| `0x407a00` | 488 | TIMING | `kernel32!GetSystemTimeAsFileTime` |
| `0x409040` | 587 | MODULE | `kernel32!FreeLibrary, FreeLibrary` |
| `0x409920` | 48 | MODULE | `kernel32!LoadLibraryW, GetProcAddress, LoadLibraryW` |
| `0x40a1d0` | 36 | MODULE | `kernel32!FreeLibrary, FreeLibrary` |
| `0x40d5f0` | 34 | FILE_IO | `kernel32!FindFirstFileW, FindClose` |
| `0x40d660` | 29 | FILE_IO | `kernel32!GetFileAttributesW, CreateDirectoryW` |
| `0x40d7c0` | 37 | FILE_IO | `kernel32!CreateFileW, GetFileTime, CloseHandle` |
| `0x413d10` | 15 | SYNC | `kernel32!CreateEventW` |
| `0x413d50` | 6 | SYNC | `kernel32!SetEvent` |
| `0x413d60` | 6 | SYNC | `kernel32!ResetEvent` |
| `0x413d70` | 9 | PROCESS | `kernel32!WaitForSingleObject` |
| `0x413d90` | 10 | THREAD | `kernel32!InitializeCriticalSection` |
| `0x413dc0` | 12 | THREAD | `kernel32!EnterCriticalSection` |
| `0x413df0` | 71 | THREAD | `kernel32!CreateThread, CloseHandle` |
| `0x414c20` | 143 | STRING_FORMAT | `kernel32!WideCharToMultiByte, WideCharToMultiByte` |
| `0x414de0` | 94 | STRING_FORMAT | `kernel32!MultiByteToWideChar, MultiByteToWideChar` |
| `0x416c70` | 45 | TIMING | `kernel32!GetSystemTime` |
| `0x417190` | 33 | MODULE | `kernel32!GetProcAddress` |
| `0x417770` | 174 | MEMORY_ALLOC | `kernel32!LocalAlloc, LocalAlloc, LocalFree` |
| `0x417f50` | 45 | PROCESS | `kernel32!GetCurrentProcess, IsWow64Process2` |
| `0x418a30` | 1034 | MODULE | `kernel32!LoadLibraryW, GetProcAddress, GetProcAddress` |
| `0x419a90` | 386 | ERROR | `kernel32!GetLastError` x3 |
| `0x41aa00` | 328 | PROCESS | `kernel32!GetCurrentProcess, advapi32!OpenProcessToken, GetTokenInformation` |
| `0x41ae50` | 192 | FILE_IO | `kernel32!GetModuleFileNameW, CreateFileW, GetFileInformationByHandle` |
| `0x41b100` | 759 | SCM | `advapi32!OpenSCManagerW, kernel32!Sleep, GetLastError` |
| `0x41bb70` | 608 | ERROR | `kernel32!SetFileAttributesW, GetLastError, DeleteFileW` |
| `0x41c8c0` | 226 | ERROR | `kernel32!GetModuleFileNameW, GetLastError, shell32!ShellExecuteExW` |
| `0x41ec60` | 267 | SCM | `advapi32!CreateServiceW, ChangeServiceConfig2W, CloseServiceHandle` |
| `0x41f3d0` | 109 | REGISTRY | `advapi32!RegOpenKeyExW, RegDeleteValueW, RegCloseKey` |

Manual-interpretation layer (SVC_ALL_1341_FUNCTIONS_MANUAL_INTERPRETATIONS.md) additionally classifies many small LOGIC_INTERNAL fns as **SIMD_COMPUTE** by mnemonic histogram (XMM/`movdqu`/`movups`). Examples: `0x401110` (SIMD_COMPUTE, 33 insns), `0x401500` (SIMD_COMPUTE, 462 insns, 36 `movdqu`), `0x402100` (SIMD_COMPUTE, 619 insns), `0x402c90` (SIMD_COMPUTE, 1084 insns), `0x403cb0` (MEMORY). The SIMD layer is consistent with libcurl's SSL/TLS + libcrypto SSE paths and bulk-byte transforms used by the populate function.

---

## Plaintext/unique/wide strings summary

### Volume

| Stream | Count |
|---|---:|
| ASCII strings (6+ chars) | 2,645 |
| Wide UTF-16LE strings (6+ chars) | 367 |
| Unique string references (xref'd) | 835 |

### Key wide (UTF-16LE) strings — service / SCM / registry / crypto / TPM

- **Service names**: `EasyAntiCheat_EOS`, `EasyAntiCheat_EOS.exe`, `EasyAntiCheat_EOS.sys`, `EasyAntiCheat_EOSSys`, `EasyAntiCheat_Setup.exe.tmp`, `Easy Anti-Cheat Service (EOS)`, `Easy Anti-Cheat Service `, `Easy Anti-Cheat (Epic Online Services)`, `Services`, `System`
- **Shared section/event names**: `Global\EasyAntiCheat_EOSBin`, `Global\EasyAntiCheat_EOSEventDriver`, `Global\EasyAntiCheat_EOSEventGame`, `Global\EasyAntiCheat_EOSEventModule`
- **Registry paths**: `Software\EasyAntiCheat_EOS`, `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation`, `SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys`, `SOFTWARE\Microsoft\Windows NT\CurrentVersion`, `EasyAntiCheat\Localization\`
- **TPM / attestation keys**: `AttestationKey`, `EacQuoteKey`, `QuoteKeyStatus`, `QuoteKeyStatusCode`, `OpaqueKeyBlob`, `PcpTpmPersistentKeyBlob`, `TpmCoreProvisioning.dll`
- **Crypto providers**: `Microsoft Platform Crypto Provider`, `Microsoft Unified Security Protocol Provider`
- **SSPI packages**: `Kerberos`, `Negotiate`, `WDigest`
- **Security descriptors**: `D:(A;OICI;GA;;;BG)(A;OICI;GA;;;AN)(A;OICI;GRGWGX;;;AU)(A;OICI;GA;;;BA)` (DACL for shared objects), `S-1-1-0` (Everyone SID)
- **Publisher strings**: `Epic Games Inc`, `Epic Games Inc.`, `Epic Games, Inc`, `Epic Games, Inc.`, `EasyAntiCheat`, `EasyAntiCheat Oy`, `Copyright Epic Games, Inc. All Rights Reserved.`
- **Setup CLI verbs**: `install`, `install %s`, `uninstall`, `repair`, `verify-and-install`, `verify-installation`, `qa-factory-reset`, `--elevated`, `--help`, `--version`
- **EventLog XPath fragments**: `<QueryList><Query Path='{{0}}'><Select>{{1}}</Select></Query></QueryList>`, `and Event/System/EventID=`, `and Event/System/Provider[@EventSourceName='`, `and Event/System/Provider[@Name='`, `Event/System/TimeCreated[timediff(@SystemTime) <= `, `Microsoft-Windows-WER-SystemErrorReporting`
- **GUID format**: `K{%08X-%04X-%04X-%02X%02X-%02X%02X%02X%02X%02X%02X}` (persisted key naming)
- **Version-info keys**: `VS_VERSION_INFO`, `VarFileInfo`, `Translation`, `StringFileInfo`, `\StringFileInfo\040904b0\InternalName`, `040904b0` (English/US + UTF-16 locale)

### Key error-log formats (wide)

- `CreateFile failed with %i.`, `CreateFile for read failed with %i.`, `WriteFile failed with %i.`
- `CreateService failed with %i`, `CreateService failed with %i.`, `DeleteService failed with %i`, `OpenSCManager failed with %i`, `OpenSCManager failed with %i.`, `OpenService failed with %i`, `StartService failed with %i.`
- `RegCreateKeyEx failed with %i`, `RegDeleteKeyW failed with %i`, `RegOpenKeyEx failed with %i`, `RegQueryValueEx failed with %i`, `RegSetValueEx failed with %i`
- `SetServiceObjectSecurity failed with %i`, `QueryServiceObjectSecurity failed with %i`, `SetEntriesInAcl failed with %i`, `SetSecurityDescriptorDacl failed with %i`, `InitializeSecurityDescriptor failed with %i`, `GetSecurityDescriptorDacl failed with %i`, `LookupAccountSid failed with %i`, `ConvertStringSidToSid failed with %i`
- `GetFileVersionInfoSizeW returned %i. LastErrorCode: %i.`, `GetFileVersionInfoW failed. LastErrorCode: %i.`, `VerQueryValueW failed. LastErrorCode: %i.`, `Invalid file attributes %X for QueryFileVersionInfo. LastErrorCode: %i.`, `VS_FIXEDFILEINFO invalid. ValueLen: %i`
- `Code signing certificate validation timed out (1/2)`, `Code signing certificate validation timed out (2/2)`, `Error reading the driver code signing certificate.`, `Error validating the driver code signing certificate.`, `Unknown driver certificate publisher: '%s'.`
- `HeapAlloc failed with %i`, `Failed to allocate %i bytes`, `Failed to delete the directory '%s' with: %i.`, `GetModuleFileName failed with %i`, `GetServicePath failed with %i.`, `GetServiceImagePathByType failed with %i`, `Empty service executable image path`, `Invalid binary size.`, `EAC unload timeout`
- `Unsupported OS. 64-bit (x86-64) version of Windows is required.`, `Malformed command-line parameters (%i)!`, `Unrecognized command-line parameters!`, `Invalid ProductId`, `Invalid arguments, missing the operation with a valid ProductId.`, `No setup action was requested, terminating.`, `Operation %u completed successfully.`, `Operation %u failed with %i.`, `Argument handling done, requested action: %u.`, `Process started, running as admin: %s.`, `Operation requires admin elevation, attempting relaunch with admin privileges.`, `Elevated process failed with %i.`, `Elevated process still lacks admin privileges, terminating.`

### Key ASCII strings — JSON event payload keys

Extracted JSON fragments embedded for the telemetry payload builder:

`"BuildId":`, `"BuildTime":"`, `"DeploymentId":"`, `"OSName":"`, `"OSVer":"`, `"ProductId":"`, `"SandboxId":"`, `"Source":"`.

### Key ASCII strings — libcurl / SSL / cookies

- `# Fatal libcurl error`
- `# Netscape HTTP Cookie File`, `# This file was generated by libcurl! Edit at your own risk.`, `# https://curl.haxx.se/docs/http-cookies.html`, `#HttpOnly_`
- `-----BEGIN CERTIFICATE-----`, `-----END CERTIFICATE-----`, `-----BEGIN PUBLIC KEY-----`, `-----END PUBLIC KEY-----`
- `schannel: invalid path name for CA file '%s': %s`, `schannel: failed to open CA file '%s': %s`, `schannel: failed to determine size of CA file '%s': %s`, `schannel: CA file exceeds max size of %u bytes`, `schannel: failed to read from CA file '%s': %s`, `schannel: failed to add certificate from CA file '%s' to certificate store: %s`, `schannel: unexpected content type '%d' when extracting certificate from CA file`, `schannel: failed to extract certificate from CA file '%s': %s`, `schannel: CA file '%s' is not correctly formatted`, `schannel: did not add any certificates from CA file '%s'`, `schannel: added %d certificate(s) from CA file '%s'`
- `public key hash: sha256//%s`
- HTTP auth: `%sAuthorization: Basic %s`, `%sAuthorization: Digest %s`, `%sAuthorization: NTLM %s`, `%sAuthorization: Negotiate %s`, `%s auth using %s with user '%s'`, ` GSS-API confidentiality`, ` GSS-API integrity`
- HTTP format: `%s HTTP/%s`, ` HTTP/%1d.%1d%c%3d`, ` HTTP/%1[23] %d`, ` RTSP/%1d.%1d%c%3d`, ` HTTP %3d`, `%s in chunked-encoding`

### Base64 alphabet (ASCII)

`ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/` (confirms b64 encode/decode for transport)

### Hex-charset strings (lookup tables)

- `0123456789ABCDEF`
- `0123456789abcdef`
- `0123456789ABCDEFabcdef-+Xx`
- `0123456789ABCDEFabcdef-+XxPp`
- `0123456789abcdefghijklmnopqrstuvwxyz`
- `0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ`
- `0123456789abcdefABCDEF:.` (IPv6-ish parse)

### Most-referenced strings

| String | Refs |
|---|---:|
| `A:0123456789-` | 18 |
| `A:curl_easy_setopt failed! Option: %i ErrCode: %i ErrStr: %s.` | 17 |
| `A:ios_base::badbit set` | 16 |
| `A:ios_base::eofbit set` | 15 |
| `A:ios_base::failbit set` | 15 |
| `A:0123456789ABCDEFabcdef-+XxPp` | 12 |
| `A:0123456789abcdefghijklmnopqrstuvwxyz` | 8 |
| `W:Software\EasyAntiCheat_EOS` | 7 (`0x407a09, 0x42c762, 0x42d506, 0x42d601, 0x42d7d5, 0x42d821, 0x42d9aa`) |
| `A:0123456789ABCDEFabcdef-+Xx` | 7 |
| `W:EasyAntiCheat_EOS` | 6 (`0x41b106`x3, `0x41bb76`, `0x42b656`, `0x431b35`) |
| `A:Content-Type` | 5 |

### C++ RTTI classes present

Standard STL inventory indicates libcurl + MSVC STL + locale machinery:
`std::ios_base`, `std::basic_filebuf<char>`, `std::basic_ostream<char>`, `std::basic_streambuf<char>`, `std::codecvt<char/wchar_t>`, `std::collate<char/wchar_t>`, `std::ctype<char/wchar_t>`, `std::messages<char/wchar_t>`, `std::moneypunct<char/wchar_t>`, `std::money_get/put<char/wchar_t>`, `std::num_get/put<char/wchar_t>`, `std::numpunct<char/wchar_t>`, `std::time_get/put<char/wchar_t>`, `std::_Facet_base`, `std::_Locimp`, `std::_System_error`, `bad_alloc`, `bad_cast`, `bad_exception`, `length_error`, `logic_error`, `out_of_range`, `range_error`, `runtime_error`, `system_error`, `type_info`.

Analytics class (RTTI): `.?AV<lambda_11>@?0??LogEventsAsync@Analytics@@SAXAAVcBackgroundWorker@easyanticheat@@W4Destinations@2@ABV?$vector@UEvent...` — confirms the telemetry sender uses an `easyanticheat::Analytics::LogEventsAsync` lambda worker over a `BackgroundWorker` thread with a `Destinations` enum and a vector of `Event` structs.

---
