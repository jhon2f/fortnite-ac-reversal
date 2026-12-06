# Section 07: Service (EasyAntiCheat_EOS.exe) — Part 2

Binary: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe` (I386, ImageBase `0x00400000`).

---

## SCM service config + dispatch table

**IAT slots used:**
- `ADVAPI32.dll!StartServiceCtrlDispatcherW` IAT @ `0x4cc22c`
- `ADVAPI32.dll!RegisterServiceCtrlHandlerExW` IAT @ `0x4cc218`
- `ADVAPI32.dll!SetServiceStatus` IAT @ `0x4cc228`
- `ADVAPI32.dll!CreateServiceW` IAT @ `0x4cc1b0`
- `ADVAPI32.dll!ChangeServiceConfig2W` IAT @ `0x4cc19c`
- `ADVAPI32.dll!OpenSCManagerW` IAT @ `0x4cc1e8`

**StartServiceCtrlDispatcherW call site:** `call dword ptr [0x4cc22c]` @ `0x42b0ff` inside fn `~0x42ae10`. Table is **built on the stack** before the call (not static .rdata).

**SERVICE_TABLE_ENTRYW array (stride 8 bytes):**

| # | lpServiceName VA | Name (wide) | lpServiceProc (ServiceMain) | Source |
|---|------------------|-------------|------------------------------|--------|
| 0 | `0x4d463c` | `EasyAntiCheat_EOS` | `0x42b650` | stack-local; runtime-copied from rdata `0x4be14c`; init rdata `0x4b19a0` |
| 1 | NULL | NULL | NULL (terminator) | stack-local |

**CreateServiceW call sites:** 2.

Site [0] @ `0x41eda5` — **user-mode service**:
- `dwDesiredAccess` = `0x000f01ff` (SERVICE_ALL_ACCESS)
- `dwServiceType` = `0x00000010` (SERVICE_WIN32_OWN_PROCESS)
- `dwStartType` = `0x00000003` (SERVICE_DEMAND_START)
- `dwErrorControl` = `0x00000001` (SERVICE_ERROR_NORMAL)
- `lpServiceName` = `[ebx]` (runtime wstring, "EasyAntiCheat_EOS")
- `lpDisplayName` = `"Easy Anti-Cheat (Epic Online Services)"`
- `lpBinaryPathName` = computed `[ebp-0x38]`
- `lpServiceStartName` = NULL (LocalSystem)

Site [1] @ `0x428549` — **kernel-driver service**:
- `lpServiceName` = `0x004bd24c` `"EasyAntiCheat_EOSSys"`
- `lpDisplayName` = `0x004bd24c` `"EasyAntiCheat_EOSSys"`
- `dwDesiredAccess` = `0x00010030` (SERVICE_STOP|SERVICE_START|0x10000)
- `dwServiceType` = `0x00000001` (SERVICE_KERNEL_DRIVER)
- `dwStartType` = `0x00000003` (SERVICE_DEMAND_START)
- `dwErrorControl` = `0x00000000` (SERVICE_ERROR_IGNORE)

**ChangeServiceConfig2W call site [0] @ `0x41eea2`:** `dwInfoLevel` = `0x00000001` (SERVICE_CONFIG_DESCRIPTION), service description = `"Provides security for online multiplayer games."`.

**OpenSCManagerW call sites:** 5.
- `0x41b292`, `0x4284f8` — `dwDesiredAccess=0x2` (SC_MANAGER_CREATE_SERVICE)
- `0x430bd8`, `0x430f31`, `0x431397` — `dwDesiredAccess=0x1` (SC_MANAGER_CONNECT)

**Service control call-sites file reports 0 hits** for all SCM-API thunks (`RegisterServiceCtrlHandlerExW` @ `0x4cc218`, `SetServiceStatus` @ `0x4cc228`, `StartServiceCtrlDispatcherW` @ `0x4cc22c`, `OpenSCManagerW` @ `0x4cc210`, `StartServiceW` @ `0x4cc230`, `CreateServiceW` @ `0x4cc1f8`, `DeleteService` @ `0x4cc1fc`) because those are direct `FF 15` calls to the *imm32* IAT VAs listed above — the thunk scanner looked for different slot IDs; the real slot IDs matched by handler-walking are the ones above.

svc installs **two** services from one binary: the user-mode Win32 own-process watchdog and the kernel-driver pair. Both SERVICE_DEMAND_START.

---

## Service body singleton

**Singleton VA: `0x4d45e0`** (BSS-zero-initialised, populated by ctor at init).

Readers: 6 (all `mov ecx, 0x4d45e0` → thiscall dispatch). Direct writers: 0.

| site VA | enclosing fn |
|---------|--------------|
| `0x42a703` | `0x42a700` |
| `0x42b715` | `0x42b650` (ServiceMain) |
| `0x42b76b` | `0x42b650` |
| `0x42b775` | `0x42b650` |
| `0x42c48c` | `0x42c430` |
| `0x42c683` | `0x42c680` |

**Struct layout (min size ≥ 88 B):**
- `+0x00..+0x1c` state dwords (ctor-written by method `0x424350`)
- `+0x08` hot field — read 5× inside init fn `0x424350`
- `+0x20..+0x38` std::string #1 (SSO buffer+size+capacity=7)
- `+0x3c` dword = 3 (enum/flag)
- `+0x40..+0x54` std::string #2 (SSO buffer+size+capacity=7)

**Thiscall methods dispatched on singleton:**
- `0x424120` — ctor for SSO strings at `+0x20..+0x54`
- `0x4241e0` — reader (reads `+0x00..+0x1c`), tail-called from `0x42a703`
- `0x424350` — **INIT** (writes `+0x00..+0x18`), called with argv-derived arg before `SetServiceStatus(SERVICE_RUNNING)`
- `0x424500` — reads `+0xc`
- `0x424520` — **Teardown()** (reads `+0x00, +0xc, +0x10`)
- `0x425570` — **Run()** — service-body main dispatcher (0x5f0-byte stack frame)

ServiceMain `0x42b650` sequence after SCM registration:
```
0x42b715  mov ecx, 0x4d45e0
0x42b71b  call 0x424350   ; INIT
0x42b728  mov [0x4d4674], 4  ; SERVICE_RUNNING
...       SetServiceStatus(SERVICE_RUNNING)
0x42b770  call 0x425570   ; Run()
0x42b77a  call 0x424520   ; Teardown()
```

The broker-handle offset is pinned at `0x4d4660` (SERVICE_STATUS_HANDLE), **sibling global** to the singleton — written by `RegisterServiceCtrlHandlerExW` @ `0x42b692`.

---

## Service control call-sites

Direct FF 15 calls to IAT slots (counts from service-control catalog):
| API | IAT | callers |
|-----|-----|---------|
| `RegisterServiceCtrlHandlerExW` | `0x4cc218` | 0 via thunk scan; real call @ `0x42b68c` |
| `SetServiceStatus` | `0x4cc228` | 0 via thunk; real calls @ `0x42b6e3`, `0x42b765`, `0x42b84f` |
| `StartServiceCtrlDispatcherW` | `0x4cc22c` | 0 via thunk; real call @ `0x42b0ff` |

All invoked inside ServiceMain `0x42b650` and dispatcher entry `0x42ae10`.

---

## Installer handlers (deep) + installer verbs

svc is **dual-mode**: when invoked by SCM, it is the anti-cheat service; when renamed/invoked as `EasyAntiCheat_EOS_Setup.exe` it enters a CLI-installer path. Uses custom argv tokenizer (not `CommandLineToArgvW` — that is NOT imported).

**Six setup verbs (option table @ `0x4b19ac`, stride 12 B, `{DWORD flagA; DWORD option_id; LPCWSTR verb_str;}`):**

| option_id | verb | setup_action | str VA | req product-id | admin? | handler VA |
|-----------|------|--------------|--------|----------------|--------|------------|
| 1 | `install` | 1 | `0x4bd5a8` | yes | yes | `0x41ab80` |
| 2 | `uninstall` | 2 | `0x4bd57e` | yes | yes | `0x41acef` |
| 3 | `repair` | 4 | `0x4bd354` | no | yes | `0x41ab8f` |
| 6 | `qa-factory-reset` | 3 | `0x4bd1e2` | no | no | `0x41bb70` |
| 4 | `verify-installation` | 5 | `0x4bd48c` | yes | no | `0x41acff` |
| 5 | `verify-and-install` | 6 | `0x4bd592` | yes | maybe | `0x41c3b0` |
| 7 | `--version` | mod | `0x4bd4b4` | no | no | `0x41e4f0` |
| 8 | `--help` | mod | `0x4bd436` | no | no | `0x41e070` |
| 9 | `--elevated` | mod | `0x4bdeea` | no | no | *(self-relaunch via ShellExecuteExW runas)* |

**Parser:** body `0x42b0f0..~0x42b5ab`. Writes table base `0x4b19b0` into state struct at `0x42b16a`, dispatches via cmp/jne cascade `0x42b1ec..0x42b4ea`. Lookup helper `0x42b9e0`. Rejects duplicates at `0x42b2fa` with log "SetupAction already specified…". Validates with `0x41e540` (`~(0x61 >> setup_action) & 1` — allows actions 1,2,3,4).

**Setup-action handler dispatcher: `0x41aa00`** — reads `edx=[ebp+8]` (setup_action), dispatches to per-verb handler.

**Handler summary:**

| verb | setup_action | fn VA | size | IAT calls | sub-calls | strings |
|------|--------------|-------|------|-----------|-----------|---------|
| `install` | 1 | `0x41ab80` | 12818 B | 36 | 202 | 27 |
| `uninstall` | 2 | `0x41acef` | 12451 B | 35 | 194 | 27 |
| `repair` | 4 | `0x41ab8f` | 12803 B | 36 | 201 | 27 |
| `verify-installation` | 5 | `0x41acff` | 12435 B | 35 | 193 | 27 |
| `verify-and-install` | 6 | `0x41c3b0` | 12805 B | 27 | 168 | 42 |
| `qa-factory-reset` | 3 | `0x41bb70` | 12695 B | 27 | 173 | 39 |

Install handler `0x41ab80` file ops (14): `CreateFileW`×2 @ `0x41af80/0x41afda`, `GetModuleFileNameW`×2 @ `0x41aeb5/0x41c913`, `CloseHandle`×6, `SetFileAttributesW`×2 @ `0x41bde1/0x41c166`, `DeleteFileW`×2 @ `0x41c063/0x41c176`, `RemoveDirectoryW` @ `0x41c1f4`. SCM ops: `OpenSCManagerW` @ `0x41b292`, `CloseServiceHandle` @ `0x41b766`. Elevation: `OpenProcessToken` @ `0x41c855`, `GetTokenInformation` @ `0x41c86e`, `ShellExecuteExW` @ `0x41cb23`.

Install-handler strings include: `"install %s"` @ `0x4bd33e`, `"ProductId already marked as installed, no action needed."` @ `0x4becee`, `"EasyAntiCheat_EOS"` @ `0x4be14c`, `"Provides security for online multiplayer games."` @ `0x4b155a`, `"Easy Anti-Cheat (Epic Online Services)"` @ `0x4b15ba`, `"OpenSCManager failed with %i"` @ `0x4bd7aa`, `"runas"` @ `0x4bd328`, `" --elevated"` @ `0x4bdee8`.

**Product-ID example `95e760e6a6a447c28dc50db3e78d060f`** appears 4× in `.rdata` (`0x4bc6ad`, `0x4bc911`, `0x4bcdb8`, `0x4bd0b9`) — **all inside `--help` usage text**; the real product-id consumed at runtime is `argv[2]` captured by `0x42c190`.

**SCM API fan-out (30 call sites across 12 APIs):** `CreateServiceW` @ `0x41eda5`, `0x428549`; `DeleteService` @ `0x428799`, `0x4311bb`; `StartServiceW` @ `0x42855e`; `ControlService` @ `0x4311b4`; `QueryServiceStatus` @ `0x430d38`, `0x430d70`; `OpenServiceW` @ `0x430bf4`, `0x430f4d`, `0x4313b6`; `OpenSCManagerW` @ `0x41b292`, `0x4284f8`, `0x430bd8`, `0x430f31`, `0x431397`; `CloseServiceHandle` × 9; `ChangeServiceConfig2W` @ `0x41eea2`; `QueryServiceObjectSecurity` @ `0x4313d4`, `0x4315ff`; `SetServiceObjectSecurity` @ `0x4319c4`; `GetCommandLineW` @ `0x488e0b` (CRT startup).

---

## Main loop pipeline semantics + 27 helpers + top handlers

**Loop span `0x4257a0..0x4276b0`** (per-record body, 0x1f10 bytes, 1812 insns, 111 direct/IAT calls). Backedge: `jb 0x4276b0 -> 0x4257a0`.

**Prologue just before loop:**
```asm
0x425784  mov   eax, [esi+0xac]      ; queue head pointer
0x42578a  mov   ecx, [esi+0xb0]      ; queue tail pointer
0x425790  mov   [esi+0x118], ecx     ; stash tail snapshot
0x425796  jmp   0x4257b9             ; enter loop
0x4257a0  add   eax, 0x24            ; next 0x24-byte record
```

Termination: `cmp eax, [esi+0x118]` compared against stashed tail; exit when head==tail. `cmp ecx, 0x20; jb 0x4257a0` is a bounds-guarded continue.

**13-stage pipeline (Stage 82):** each iteration applies a fixed sequence to one 0x24-B work-item record. 1 dispatcher call per record → 1 telemetry event per record.

| # | Handler VA | Label | Role | Count | First VA |
|---|------------|-------|------|-------|----------|
| 1 | `0x0044c724` | CRT_FREE | CLEANUP | 33 | `0x004257ae` |
| 2 | `0x00416d10` | HMAP_INS | MAP_INSERT | 1 | `0x004257ea` |
| 3 | `0x004049e0` | STR_ASSIGN | COPY | 17 | `0x00425813` |
| 4 | `0x0044c6f4` | CRT_NEW | ALLOCATE | 22 | `0x004258bd` |
| 5 | `0x00485720` | MEMCPY | COPY | 11 | `0x00425929` |
| 6 | `0x00402b50` | STR_COPY | COPY | 12 | `0x00425947` |
| 7 | `0x00428150` | COMPOSITE | COMPOSITE | 2 | `0x00425b22` |
| 8 | `0x00414430` | VSNPRINTF | FORMAT | 4 | `0x00425fdc` |
| 9 | `0x004139f0` | VEC34 | VECTOR_INSERT | 3 | `0x00426779` |
| 10 | `0x00413440` | DISPATCHER_24 | DISPATCH | 1 | `0x004267a8` |
| 11 | `0x0040a2a0` | LOGGER | LOG | 1 | `0x00426e19` |
| 12 | `0x00428c30` | LIST34_INS | VECTOR_INSERT | 2 | `0x00426ff6` |
| 13 | `0x00428fc0` | LIST38_INS | VECTOR_INSERT | 1 | `0x00427470` |

**27 helpers total (Stage 104):** 13 pipeline + 10 CRT runtime + 4 custom service.
- CRT helpers: `0x00402c20` STR_DTOR (32 calls, 107 B), `0x00405820` STR_TOO_LONG (11), `0x00404fa0` TWO_STR_DTOR (3), `0x00495efa` FAST_FAIL (3), `0x00408580` REC4_DTOR (2), `0x00412bc0` VEC34_DTOR_A (2), `0x0040cfd0` REC_DTOR (1), `0x00412ca0` VEC_DTOR_C (1), `0x004282b0` VEC34_DTOR_B (1), `0x00428340` VEC50_DTOR (1).
- Custom service:
  - `0x00407a00` RECORD_BUILDER (1884 B) — reads 19 `ErrRpt_*` registry values from `HKLM\Software\EasyAntiCheat_EOS` into caller record, snapshots `last-initialization-time` via `GetSystemTimeAsFileTime` @ `0x407b61`.
  - `0x0040a9c0` ID_COMPOSER_SEH (1965 B) — SEH-wrapped (`fs:[0]=0x40d5b0` @ `0x40a9ed`); formats `"%s:%X:%X"` via `0x417ff0` to compose case/event identifier.
  - `0x0040ffd0` MAP_PROBE_SEH (489 B) — cookie-protected hashmap probe on buckets `0x4d2070/0x4d2084/0x4d2088`.
  - `0x004128b0` TLV_PARSER_SEH (772 B) — SEH-wrapped (`fs:[0]=0x413cd0` @ `0x4128c9`); decodes SSO buffer via `0x4101c0`.

**Top-3 handlers (deep carve):**
- `sub_0x44c724` (14 B, 7 insns) — **operator delete thunk** (579 direct callers; tail into `sub_0x46a122`).
- `sub_0x44c6f4` (33 B, 15 insns) — **operator new with new-handler retry loop** (229 callers; calls `sub_0x492a20` malloc, on failure `sub_0x49b3e0`).
- `sub_0x4049e0` (190 B, 72 insns) — **std::string::assign(const char*)** (66 callers; SSO threshold 0xf, heap thresholds 0x17/0xfff).

**Dispatcher 0x413440 (DETECTION_DISPATCH):** 24-way cmp-tree. String refs include:
- `"AntiCheat.Info.DriverInitResult"` @ `0x004b0bc7`
- `"AntiCheat.Warning.GameTerminationAbnormal"` @ `0x004b0b08`
- `"AntiCheat.Error.Theia"` @ `0x004b0c8b`
- `"AntiCheat.Error.GameApplicationError"` @ `0x004b0aa1`
- `"AntiCheat.Info.DriverUnloadDuration"` @ `0x004b0c29`

**Work-item record layout (0x24 B, stride 0x24):**
| Offset | Interpretation |
|--------|----------------|
| `0x00` | buffer pointer / type byte (DWORD, 48 accesses) |
| `0x04` | parameter / handle |
| `0x08` | payload field 1 |
| `0x10` | payload field 3 |
| `0x14` | payload field 4 |
| `0x18` | payload field 5 |
| `0x1c` | payload field 6 |
| `0x20` | payload field 7 / tail marker |

---

## Orchestrator reachability

Top-10 orchestrators by direct-call fanout and transitive reach:

| fn | size | direct calls | transitive reach |
|----|------|--------------|------------------|
| `0x4ae6e1` | 5897 B | 107 | 3 fns |
| `0x45f453` | 3101 B | 83 | 11 fns |
| `0x46e528` | 3152 B | 78 | 65 fns |
| `0x472ff8` | 3152 B | 78 | 68 fns |
| `0x455ed9` | 3571 B | 76 | 31 fns |
| `0x4504bb` | 2252 B | 73 | 59 fns |
| `0x477f78` | 2597 B | 73 | 61 fns |
| `0x476b31` | 2587 B | 71 | 63 fns |
| `0x46aeca` | 1166 B | 66 | **122 fns** |
| `0x46b380` | 1166 B | 66 | **122 fns** |

---

## Named events

CreateEventW IAT thunk @ `0x004cbf40` (5 callers).

**Three shared-section sync events (prefix `Global\EasyAntiCheat_EOS…`):**

| VA | string | slot | creator VA | enclosing fn |
|----|--------|------|------------|--------------|
| `0x004bde7a` | `Global\EasyAntiCheat_EOSEventModule` | `[esi+0x10]` | `0x00424490` | `0x004243c0` |
| `0x004bd362` | `Global\EasyAntiCheat_EOSEventDriver` | `[esi+0x14]` | `0x004244a7` | `0x004243c0` |
| `0x004bde36` | `Global\EasyAntiCheat_EOSEventGame` | `[esi+0x18]` | `0x004244be` | `0x004243c0` |

All three created inside the shared-section creator fn `0x004243c0` immediately after `CreateFileMappingW` + `MapViewOfFile`. The `EventDriver` event is SetEvent-signalled at `0x00424eff` (stager's shared-section-ready signal, Stage 78's `[esi+0x14]` slot).

**IAT slots:** `CreateEventW` `0x004cbf40` (5), `SetEvent` `0x004cc110` (3 — sites `0x00413d55`, `0x0042450b`, `0x00424eff`), `ResetEvent` `0x004cc100` (1 — `0x00413d65`), `CloseHandle` `0x004cbf30` (41), `WaitForSingleObject` `0x004cc168` (5), `WaitForMultipleObjects` `0x004cc164` (4).

No `OpenEventW` call sites — the events are **produced** by svc and consumed by adll preflight / kernel-driver proxy in a different binary.

---

## Periodic worker 0x4253C0 (deep + carve)

**Verdict (Stage 109):** NOT a periodic worker — it is a **thin tail-call stub** that delays and jumps.

**`0x004253c0` disasm (20 B, 6 insns):**
```asm
0x004253c0: push ebp
0x004253c1: mov ebp, esp
0x004253c3: push 0x7530
0x004253c8: call dword ptr [0x4cc128]   ; Sleep(30000)
0x004253ce: pop ebp
0x004253cf: jmp 0x4250a0                ; tail-call HKLM TPM EacQuoteKey writer
```

Semantics: `Sleep(30000)` then tail-call `0x004250a0` (the HKLM registry writer for the TPM `EacQuoteKey` opaque blob). Launched **on-demand** as delayed retry when the reg write returned 2 (transient TPM error) via `CreateThread` wrapper `0x00413e20` call @ `0x00424655`.

**Stage 100 originally labelled `0x00413df0` as PERIODIC_WORKER** — **REJECTED.** Fn `0x00413df0` is a **CreateThread entry-point trampoline** (`thread_start_shim`, 48 B, 22 insns). It:
1. Loads descriptor at `[ebp+8]`.
2. Reads `ecx = desc[0]` (fn ptr), `edi = desc[1]` (arg).
3. Calls `[0x4cb9d8]` (CFG `__guard_dispatch_icall_fptr` — pass-through stub `0x00439b50`).
4. `call ecx` — real worker.
5. Frees desc via `0x44c724`, returns 0.

Wrapper `0x00413e20` is called **3 times**, dispatching 3 real workers:
- `0x00423d50` (529 B, 128 insns) from `0x00423b75`
- `0x00423fd0` (296 B, 83 insns) from `0x00424365` — resolves 2 exports via `LoadLibraryW`+`GetProcAddress`+indirect call via `[0x4cb9d8]`
- `0x004253c0` (373 B when merged with `0x4253e0`) from `0x00424655` — the TPM retry stub

**Actual periodic logic lives in `0x004253e0`** (process-exit watcher, 341 B, 109 insns) — wraps `K32GetProcessImageFileNameW` @ `0x0042542a` + `WaitForMultipleObjects` @ `0x00425441`/`0x004254fb` on `{shutdown_event, hProcess}` with `nCount=2`, `dwMilliseconds=INFINITE`. Dispatches to respawn-scan helper `0x004283d0` (K32EnumProcesses + path compare).

---

## Pipe case ID source + global pipe queue + pipe readers

**6 ReadFile call sites in svc** (ReadFile IAT slot `0x004cc0f4`):

| call VA | enclosing fn |
|---------|--------------|
| `0x00432a9f` | `0x004329c0` |
| `0x00480b04` | `0x00480940` |
| `0x0049660e` | `0x00496341` |
| `0x00496960` | `0x004968a1` |
| `0x00496ae0` | `0x004969f4` |
| `0x0049a8ca` | `0x0049a7f5` |

**Case_id byte offset: `+0` of pipe receive buffer.** Primary handler reads this byte and dispatches via case-branch chain within 0x200 bytes.

**Primary pipe handler `0x004246f0`** (0x9b0 B, 28 case branches). Known case-cmp anchors:
- `0x004248c7 movzx eax, byte ptr [ebp - 0xa4]` — case_id read
- `0x004248eb cmp dword ptr [ecx + 0x14], 0x12` — first case cmp
- 28 total cmp+jcc dispatch anchors

**Pipe-reader deep trace** (Stage 28, window 0x600 B per reader): NONE of the 6 reader fns reaches broker `0x004d4660` / broker-writer fn `0x0042b650` / dispatcher `0x00413440` within depth-3 BFS. Pipe is **producer-consumer decoupled** — readers parse pipe messages and enqueue via shared data structure; separate consumer path consumes queue and invokes broker.

**Reader `0x00480940` RF-0 @ `0x00480b04`:** lpBuffer = `[ebp - 0x110]`; case anchors @ `0x00480b26 mov byte ptr [ebx + esi], 0`, `0x00480b30 cmp byte ptr [edi], 0`, `0x00480b51 movzx ecx, byte ptr [esi + 0x1b]`.

**Reader `0x00496341` RF-0 @ `0x0049660e`:** lpBuffer = `[ebp - 0x18]`; case dispatches on `byte ptr [edx + eax + 0x28]` (`je 0x4965e2`), `byte ptr [ebp - 1]` cmp vs `0x02`/`0x6d`.

**Global pipe queue (Stage 39):** no direct `[imm32]` intersection between the 6 readers and consumer wrapper `0x00425570`. Consumer opens with `sub esp, 0x5f0; mov esi, esp` — every `esi+N` deref inside consumer is a **local stack buffer**, not .data. Dispatcher-call setup @ `0x004267a8` pushes `lea eax, [esi+0xb8]`+`lea eax, [esi+0x94]` — both stack locals. The "queue" consumed is the dispatcher's **per-invocation event struct** allocated on the consumer wrapper's own stack. Three readers write `dword ptr [0x4d54c4], eax` @ `0x00496d06` (candidate `__security_init_cookie` adjacency).

**Chain:**
```
pipe reader(s) [0x004329c0 0x00480940 0x00496341 0x004968a1 0x004969f4 0x0049a7f5]
    -- parse pipe message, hand-off synchronously --
consumer wrapper 0x00425570
    allocates stack frame esp -= 0x5f0; esi := esp
    populates [esi+0x94], [esi+0xb8], [esi+0x64]
    -> call 0x004267a8 (dispatcher)
    -> broker writer fn 0x0042b650
    -> write broker 0x004d4660
    -> dispatcher 0x00413440 (24-way event emit)
```

---

## IOCTL receive decoder (talking to driver)

Driver device paths / event names are **absent** from .rdata in ASCII and UTF-16:
- `Global\EAC_EOSEventDriver` — not present
- `\\.\EasyAntiCheat_EOS` — not present

But `EasyAntiCheat_EOS` stem IS present 10 ASCII + 10 UTF-16 times — the full device/event paths are built at **runtime** via snprintf/wsprintf from this stem.

**EasyAntiCheat_EOS stem imm32 references:** 8 .text materialisation sites across 5 distinct enclosing fns.

**IPC-related IAT slots:**
- `ReadFile` IAT `0x004cc0f4` — 0 thunks (6 direct callers above)
- `WaitForSingleObject` IAT `0x004cc168`, `WaitForSingleObjectEx` `0x004cc16c`
- `CreateEventW` `0x004cbf40`, `CreateFileW` `0x004cbf48`, `WriteFile` `0x004cc17c`
- NOT imported: `DeviceIoControl`, `GetOverlappedResult`, `OpenEventW`, `CancelIo` — all dynamic via `GetProcAddress`

**Candidate IOCTL receive handlers (ranked):**

| rank | fn | score | strings | IAT | loop |
|------|----|-------|---------|-----|------|
| 1 | `0x004246f0` | 5 | `EasyAntiCheat_EOS` | CreateFileW×4, WriteFile×1 | Y |
| 2 | `0x0041b100` | 4 | `EasyAntiCheat_EOS` | — | Y |
| 3 | `0x0041bb70` | 4 | `EasyAntiCheat_EOS` | — | Y |
| 4 | `0x0042ae10` | 4 | `EasyAntiCheat_EOS` | — | Y |
| 5 | `0x0042b650` | 2 | `EasyAntiCheat_EOS` | — | N |

One hash candidate found in `0x004246f0`: `cmp VA 0x004248a6`, hash `0x05ffffe5` (no match against standard event-name hash corpus). One 24-entry u32 table candidate @ `0x004b1d18` (all `0x01010101`-ish, no match).

---

## Resources (RCDATA, etc.)

`.rsrc` section size: **0x22200 bytes (~136 KB)**.

| Type | Id | lang | RVA | size |
|------|----|------|-----|------|
| RT_ICON | Id1 | 0x0409 | `0xd8270` | 13,584 B |
| RT_ICON | Id2 | 0x0409 | `0xdb780` | 67,624 B |
| RT_ICON | Id3 | 0x0409 | `0xebfa8` | 38,056 B |
| RT_ICON | Id4 | 0x0409 | `0xf5450` | 9,640 B |
| RT_ICON | Id5 | 0x0409 | `0xf79f8` | 4,264 B |
| RT_ICON | Id6 | 0x0409 | `0xf8aa0` | 2,440 B |
| RT_ICON | Id7 | 0x0409 | `0xf9428` | 1,128 B |
| RT_GROUP_ICON | APP_ICON | 0x0409 | `0xf9890` | 104 B |
| RT_VERSION | Id1 | 0x0409 | `0xf98f8` | 752 B |
| RT_MANIFEST | Id1 | 0x0409 | `0xf9be8` | 1,515 B |

No RCDATA — svc does not embed a payload in resources (adll/bdll live elsewhere).

---

## Shared section creator

**Shared section name `EasyAntiCheat_EOSBin`** — UTF-16LE @ `0x004bd4d6` (prefixed by `Global\` @ `0x004bd4c8`).

**Creator fn: `0x004243c0`** @ CreateFileMappingW call site `0x00424412`.

**CreateFileMappingW args:**
- `hFile` = `-1` (page-file backed)
- `lpName` = `0x4bd4c8` (`Global\EasyAntiCheat_EOSBin`)
- `dwMaximumSizeLow` = `0x6000000` = **96.0 MiB**
- `dwMaximumSizeHigh` = `0`
- `flProtect` = `0x4` = PAGE_READWRITE

**IAT slots:** CreateFileMappingW `0x004cbf44` (1 caller), MapViewOfFile `0x004cc0c4` (1 caller — `0x00424436`).

**Disassembly skeleton (`0x004243c0`):**
```
0x004243ec  push 0x4beede        ; (ACL / security-descriptor initializer?)
0x004243f1  call 0x4afdea        ; build SD
0x00424401  push 0x4bd4c8        ; Global\EasyAntiCheat_EOSBin
0x00424406  push 0x6000000       ; dwMaximumSizeLow = 96 MiB
0x0042440b  push 0               ; dwMaximumSizeHigh
0x0042440d  push 4               ; PAGE_READWRITE
0x0042440f  push edi             ; lpSecurityAttributes
0x00424410  push -1              ; hFile = INVALID_HANDLE
0x00424412  call [0x4cbf44]      ; CreateFileMappingW
0x00424418  mov [esi+4], eax     ; store section handle
0x00424436  call [0x4cc0c4]      ; MapViewOfFile
0x0042443c  mov [esi+8], eax     ; store view pointer
0x00424447  mov [eax], 1
0x00424450  mov [eax+4], 0x6000000   ; section size
0x0042446e  mov [eax+0xc], 0x10005
0x00424475  mov [eax+8], 0x90000
0x00424486  push 0x4bde7a        ; Global\EasyAntiCheat_EOSModule
0x00424490  call [0x4cbf40]      ; CreateEventW
0x00424496  mov [esi+0x10], eax
0x0042449d  push 0x4bd362        ; Global\EasyAntiCheat_EOSDriver
0x004244a7  call [0x4cbf40]      ; CreateEventW
0x004244ad  mov [esi+0x14], eax
0x004244b4  push 0x4bde36        ; Global\EasyAntiCheat_EOSGame
0x004244be  call [0x4cbf40]      ; CreateEventW
0x004244c4  mov [esi+0x18], eax
```

**Classification:** bdll source = **embedded .rdata blob decrypted at runtime** — no resource/file API calls observed in creator fn's first 0x400 B; the bdll image is stored as encrypted blob and decrypted into the mapped view at runtime (copy via memcpy/rep movsd).

---

## SEH helpers

Four main-loop callees in the `custom_service` bucket:

| fn VA | label | size B | insns | SEH? | SEH setup VA | handler |
|-------|-------|--------|-------|------|--------------|---------|
| `0x00407a00` | RECORD_BUILDER | 1884 | 488 | N | — | — |
| `0x0040a9c0` | ID_COMPOSER_SEH | 1965 | 555 | **Y** | `0x40a9f7` | `0x40d5b0` @ `0x40a9ed` |
| `0x0040ffd0` | MAP_PROBE_SEH | 489 | 150 | N | — | — |
| `0x004128b0` | TLV_PARSER_SEH | 772 | 239 | **Y** | `0x4128d0` | `0x413cd0` @ `0x4128c9` |

**RECORD_BUILDER `0x00407a00`** — error-report state loader:
- Opens `HKLM\Software\EasyAntiCheat_EOS` via helper `0x4170c0` (RegOpenKeyExW wrapper).
- Issues 19 RegQueryValueExW reads via helper `0x417140` for 25 `ErrRpt_*` values: `ErrRpt_GameState`, `ErrRpt_ServiceState`, `ErrRpt_LastInitTime`, `ErrRpt_LastInitInfo1/2`, `ErrRpt_LastInitProductId/SandboxId/DeploymentId/BuildId`, `ErrRpt_LastUnloadDuration`, `ErrRpt_LastProductId`, `ErrRpt_GameCrashProductId/PID/CreateTime/ExitTime/ExitStatus/Info01..14`.
- Snapshots `last-initialization-time` via `GetSystemTimeAsFileTime` @ `0x407b61` (IAT slot `0x4cc044`).
- Populates record state flag at `[esi+0xe0]`, filetime-pair `[edi+0x74/+0x78]`, crash flag `[edi+0xe1]`, 4 SSO std::strings at `[esp+0x5c/+0x74/+0x8c/+0xb0]`.

**ID_COMPOSER_SEH `0x0040a9c0`** — SEH-wrapped composite builder — walks stride-0x50 vector dtor-ing elements, formats `"%s:%X:%X"` via `0x417ff0` to compose case/event identifier under __try/__except.

**MAP_PROBE_SEH `0x0040ffd0`** — cookie-protected hashmap probe (`xor ebp, [0x4d2340]`) on buckets at `0x4d2070/0x4d2084/0x4d2088`; resolves key via `0x405830`.

**TLV_PARSER_SEH `0x004128b0`** — SEH-wrapped parser; decodes SSO buffer via `0x4101c0`, branches on result flag, performs record stitching.

---

## Stager callee read + retry rationale

**Stager fn: `0x004246f0`** (0xcc4 B, 878 insns, size 3268).

**IAT slots:** CloseHandle `0x4cbf30`, CreateFileW `0x4cbf48`, DeleteFileW `0x4cbf58`, GetFileAttributesW `0x4cbff0`, GetLastError `0x4cc008`, MoveFileExW `0x4cc0cc`, MoveFileW `0x4cc0d0`, SetFileAttributesW `0x4cc114`, Sleep `0x4cc128`.

**Unrolled retry sequence (3 attempts):**
- CreateFileW `0x424a7b` (GENERIC_WRITE, SHARE_NONE, CREATE_ALWAYS) → Sleep 5000 ms `0x424a9f` → CreateFileW `0x424b61` → Sleep 5000 ms `0x424b81` → CreateFileW `0x424bb7`
- One read-open: CreateFileW `0x424c84` (GENERIC_READ, SHARE_R, OPEN_EXISTING)
- SetFileAttributesW `0x424a47` (clears R/O|HIDDEN first)

**Retry classification:** exclusivity-acquisition. `SetFileAttributesW(FILE_ATTRIBUTE_NORMAL)` clears R/O|HIDDEN; then CreateFileW `GENERIC_WRITE|FILE_SHARE_NONE|CREATE_ALWAYS` attempts exclusive overwrite, retrying on `ERROR_SHARING_VIOLATION` (`xor edx, 0x20` pattern at `0x424a8f`, `0x424b75`, `0x424bcb`; 0x20 = ERROR_SHARING_VIOLATION).

Retry is **unrolled linearly** (bounded 3 attempts, no backward branch). Sleep durations: [5000 ms, 5000 ms].

**Stager-callee bdll-read (Stage 88):** 57 E8 call sites, 26 unique targets. The **populate fn** is `0x00495efa` (0x7f0 B, called from stager @ `0x00424fd9` and `0x00425382`) — contains one `ReadFile` call @ `0x0049660e`:
- `hFile` = 0, `lpBuffer` = `eax`, `nNumberOfBytesToRead` = `ebx` (runtime-derived), `lpNumberOfBytesRead` = `ebx`, `lpOverlapped` = `[ebp-0x14]`.
- `[esi+N]` shared-section struct access: `cmp byte ptr [esi+8], 0` @ `0x004960f8`, `and dword ptr [esi+4], 0` @ `0x00496104`, `mov byte ptr [esi+8], 1` @ `0x00496109`, `mov eax, dword ptr [esi+4]` @ `0x00496117`.

Size comes from a prior header-prefix read or from the section size constant `0x6000000` (96 MiB). SetEvent signal @ `0x00424eff` on `[esi+0x14]` = `Global\EasyAntiCheat_EOSEventDriver`.

---

## Statically-linked libcurl

svc.exe is statically linked with **libcurl + Schannel TLS**. Byte-verified via embedded diagnostic strings in `.rdata`:

**libcurl error strings:**
- `"schannel: TLS 1.3 is not yet supported"` @ `0xc162a`
- `"schannel: unable to re-allocate memory"` @ `0xbe715`
- `"schannel: unable to allocate memory"` @ `0xbe73d`
- `"schannel: CertGetCertificateChain error mask: 0x%08x"` @ `0xbe954`
- `"schannel: failed to setup confidentiality"` @ `0xbe5e4`
- `"schannel: Failed to open cert store %x %s, last"` @ `0xbe9a4`
- `"SSL/TLS connection timeout"` @ `0xbeae0`
- `"SSL public key does not match pinned public key"` @ `0xbe7d8`
- `"ssloc inet_ntop() failed with errno %d: %s"` @ `0xbf868`
- `"SSL connect error"` @ `0xbfa7c`
- `"NTLM handshake failure (empty challenge message)"` @ `0xc5cb4`
- `"NTLM handshake failure"` @ `0xc45b9`
- `"sspi: MakeSignature failed, error 0x%08lx"` @ `0xc45b9`
- `"public key hash: sha256//%s"` @ `0xc4a79`
- `"DOH request %s"` — DNS-over-HTTPS

**Standard libcurl diagnostic strings from `lib/vtls/schannel.c` and `lib/vauth/ntlm.c`.** Certificate pinning is **active** — confirmed by `"SSL public key does not match pinned public key"`.

**CryptoAPI algorithm IDs:** `CALG_AES`, `CALG_AES_128/192/256`, `CALG_SHA_256`, `CALG_SHA1`, `CALG_MD5`, `CALG_HUGHES_MD5`, `CALG_SSL3_SHAMD5`, `CALG_RC5`, `CALG_HMAC`, `CALG_HASH_REPLACE_OWF`, `CALG_DH_SF`, `CALG_ECDH`, `CALG_ECDSA`, `CALG_TLS1PRF`, `CALG_TLS1_MASTER`, `CALG_SCHANNEL_MASTER_HASH`.

**SSPI status codes:** `SEC_E_SECPKG_NOT_FOUND`, `SEC_E_NO_PA_DATA`, `SEC_E_MAX_REFERRALS_EXCEEDED`, `SEC_E_INVALID_PARAMETER`, `SEC_E_INTERNAL_ERROR`, `SEC_E_ALGORITHM_MISMATCH`, `SEC_I_SIGNATURE_NEEDED`.

**OID strings in .rdata:** `sha256WithRSAEncryption`, `sha1WithRSAEncryption`, `md5WithRSAEncryption`, `sha384WithRSAEncryption`, `rsaEncryption`, `ecPublicKey`, `RSA Public Key`, `dsa-with-sha1`, `ecdsa-with-SHA1`, `2.5.4.41/.11/.44` (DN), `1.2.840.113549.*`.

HTTP engine patterns in .rdata: `HTTP/1.1` ×2, `HTTP/1.0` ×2, `POST` ×5, `Transfer-Encoding` ×6, `libcurl` ×8, `Curl_` ×3, `curl_easy` ×1, `Content-Length` ×7, `Host: ` ×3, `Accept: ` ×1.

---

## Telemetry endpoints + sender

**Endpoint 1 (EOS SDK telemetry):**
```
https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data
  ?AppVersion=1.0.0
  &AppEnvironment=Production
  &UploadType=sdkevents
  &AppID=EOSSDK.AntiCheatExt.Service
  &SessionId=<SessionId>
```

**Endpoint 2 (legacy EAC telemetry):**
```
https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data
  ?AppVersion=1.0.0
  &AppEnvironment=Production
  &UploadType=eteventstream
  &AppID=easyanticheat
  &SessionId=<SessionId>
```

**URL strings (.rdata):**
| string | .rdata off | VA | xref push sites |
|--------|------------|----|-----------------|
| `api.epicgames.dev/telemetry/data/datarouter/api/v1/public/da` | `0xafc34` | `0x004b0834` | 0 |
| `datarouter.ol.epicgames.com/datarouter/api/v1/public/data` | `0xafce8` | `0x004b08e8` | 0 |
| `https://api.epicgames.dev` | `0xafc2c` | `0x004b082c` | 1 (@ `0x004131c8`, fn `0x00413160`) |
| `https://datarouter.ol.epicgames.com` | `0xafce0` | `0x004b08e0` | 1 (@ `0x0041324c`, fn `0x00413160`) |
| `AppVersion=1.0.0` | `0xafc73/0xafd22` | `0x004b0873/0x004b0922` | — |
| `AppEnvironment=Production` | `0xafc84/0xafd33` | `0x004b0884/0x004b0933` | — |
| `UploadType=sdkevents` | `0xafc9e` | `0x004b089e` | — |
| `UploadType=eteventstream` | `0xafd4d` | `0x004b094d` | — |
| `AppID=EOSSDK.AntiCheatExt.Service` | `0xafcb3` | `0x004b08b3` | — |
| `AppID=easyanticheat` | `0xafd66` | `0x004b0966` | — |
| `SessionId=` | `0xafcd5/0xafd7a` | `0x004b08d5/0x004b097a` | — |
| `Service/1.5.9` | `0xafd85` | `0x004b0985` | — |
| `Easy Anti-Cheat EOS/1.0.0` | `0xafe0c` | `0x004b0a0c` | 1 (@ `0x00412e97`, fn `0x00412d30`) |
| `application/json` | `0xafdee` | `0x004b09ee` | 1 (@ `0x00412d9a`, fn `0x00412d30`) |
| `User-Agent: ` | `0xc6364` | `0x004c6f64` | 1 (@ `0x00442cf0`, fn `0x00442c80`) |

**HTTP headers:** `User-Agent: Service/1.5.9` (also `Easy Anti-Cheat EOS/1.0.0`), `Content-Type: application/json`.

**Payload JSON keys (byte-verified in .rdata):** `entId` @ `0x4b0800`, `OSName` @ `0x4b080a/0x4b0809`, `OSVer` @ `0x4b0814`, `BuildId` @ `0x4b081e`, `events` @ `0x4b08ac/0x4b095a`.

**Event names (prefix `AntiCheat.`):**
- `AntiCheat.Generic.TestValue`
- `AntiCheat.Error.Bugcheck` (BSOD / bugcheck report)
- `AntiCheat.Error.Bugcheck*Description`
- `AntiCheat.Info.DriverInitResult` @ `0x004b0bc7`
- `AntiCheat.Warning.GameTerminationAbnormal` @ `0x004b0b08`
- `AntiCheat.Error.Theia` @ `0x004b0c8b`
- `AntiCheat.Error.GameApplicationError` @ `0x004b0aa1`
- `AntiCheat.Info.DriverUnloadDuration` @ `0x004b0c29`

**OS info source:** reads `SOFTWARE\Microsoft\Windows NT\CurrentVersion` for `OSName`/`OSVer`/`BuildId`.

**WinHttp use (proxy discovery only — real HTTP is libcurl):**
| api | .rdata VA | xref VA | enclosing fn |
|-----|-----------|---------|--------------|
| `WinHttpOpen` | `0x004bbdc9` | `0x004029fa` | `0x00402950` |
| `WinHttpGetIEProxyConfigForCurrentUser` | `0x004bbd05` | `0x004029dc` | `0x00402950` |
| `WinHttpGetProxyForUrl` | `0x004bbdf2` | `0x00402a1a` | `0x00402950` |
| `winhttp.dll` | `0x004bbe08` | `0x00402993` | `0x00402950` |

**Primary sender function (byte-derived):** `0x00413160` (common parent of URL push sites).

**Dispatcher @ `0x413440`** fires one event per queue record. The sender flushes multiple events into a single POST body (`events` array). Full pipeline:
```
[event producer] AntiCheat.* triggers across svc
  -> [dispatcher @ 0x413440] selects event name, builds per-event record
  -> [queue push] shared event queue (per-record 0x24 B)
  -> [periodic worker] flush tick
  -> [JSON body builder] snprintf of {entId, OSName, OSVer, BuildId, events:[...]}
  -> [proxy resolve] WinHttp* for proxy discovery
  -> [libcurl POST] libcurl + Schannel TLS (cert-pinned)
     POST https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data
          User-Agent: Service/1.5.9
          Content-Type: application/json
```

---

## TPM attestation (fn disasm + call sites + manual walkthrough + service crypto disasm)

**TPM attestation fn range: `0x433a40..0x433d00`** (I386).

**6 TBS API trampolines (all cluster here):**
- `0x4afe3e` → `tbs.dll!Tbsip_Submit_Command`
- `0x4afe44` → `tbs.dll!Tbsip_Context_Close`
- `0x4afe4a` → `tbs.dll!Tbsip_Cancel_Commands`
- `0x4afe50` → `tbs.dll!Tbsi_Context_Create`
- `0x4afe56` → `tbs.dll!Tbsi_GetDeviceInfo`

**Call sites with pushed args:**

| site | API | args pushed (last few) |
|------|-----|-------------------------|
| `0x433af2` | Tbsip_Submit_Command | `[esi+0x48]`, 0, 0xc8, `[esi+0x4c]`, `[esi+0x50]`, ebx, edi |
| `0x433b66` | Tbsip_Context_Close | `[esi+0x48]` |
| `0x433b87` | Tbsip_Cancel_Commands | `[eax+0x48]` |
| `0x433c3f` | Tbsi_Context_Create | ebx (`[edi+0x48]`), `[esp+0x10]` |
| `0x433c52` | Tbsi_GetDeviceInfo | 0x10, esp |
| `0x433c7a` | Tbsip_Context_Close | `[ebx]` |

**TPM-session vtable initialised at `0x433bb0..0x433c3f`:** writes sentinel magic `[edi+4]=0xfbf2afa3`, `[edi]=0x761e188a`, versioning `[edi+8]=2`, and 7 vtable entries:
```
[edi+0xc]  = 0x433a30  ; (unknown)
[edi+0x10] = 0x433a90  ; attestation (Tbsip_Submit_Command path)
[edi+0x14] = 0x433b30  ; Close (Tbsip_Context_Close + heap free)
[edi+0x18] = 0x433b80  ; Cancel (Tbsip_Cancel_Commands)
[edi+0x1c] = 0x433ba0  ; stub returning 0xa0002
[edi+0x20] = 0x433ba0
[edi+0x28] = 0x433ba0
```
Device info check: `cmp dword ptr [esp+4], 2 jne 0x433c78` — requires TBS device info **version 2** (TPM 2.0).

**NCrypt call sites (15 TPM/NCrypt sites total):**
- `NCryptOpenStorageProvider` via trampoline `0x4afdf0`, called @ `0x425113`. Provider name imm `0x4bd3aa` = **"Microsoft Platform Crypto Provider"** (UTF-16).
- `NCryptImportKey` via `0x4afdf6` @ `0x425178` (imports from `0x4be094` blob, flags 0xc).
- `NCryptFreeObject` via `0x4afdfc` (5 callers: `0x425186`, `0x425225`, `0x42522d`, `0x42539a`, `0x4253a2`).
- `NCryptExportKey` via `0x4afe02` (2 callers: `0x4251b4`, `0x42520d`; exports with blob type `0x4be0c4`).

**NCryptOpenStorageProvider call pattern @ `0x425113`:**
```asm
0x4250fa  mov [ebp-0x28], 0
0x425108  lea ebx, [ebp-0x4c]       ; phProvider*
0x42510b  push 0                    ; dwFlags
0x42510d  push 0x4bd3aa             ; "Microsoft Platform Crypto Provider"
0x425112  push ebx                  ; phProvider
0x425113  call 0x4afdf0             ; NCryptOpenStorageProvider
```

**Service/crypto fn disasm (17 service fns):** includes `0x41b106` (1739 B, `OpenSCManagerW`/`CloseServiceHandle`/`GetLastError`/`Sleep`); `0x41ed00` (171 B, `CreateServiceW`); `0x41ee81` (39 B, `ChangeServiceConfig2W` @ `0x41eea2`); `0x41eea8` (12 B, `CloseServiceHandle`); `0x4241e6` (218 B, `CloseServiceHandle`+`CloseHandle`+`UnmapViewOfFile`).

**Opaque blob registry writer (Stage from stager retry):** fn `0x004250a0` writes the exported TPM-key blob to `HKLM\Software\EasyAntiCheat_EOS\OpaqueKeyBlob` via `RegSetValueExW` (fn `0x4251e2` uses `RegOpenKeyExW`/`RegSetValueExW`/`RegCloseKey` + string `OpaqueKeyBlob`).

**TPM callchain:** NCryptOpenStorageProvider("Microsoft Platform Crypto Provider") → NCryptImportKey → NCryptExportKey → RegSetValueExW("OpaqueKeyBlob"). In parallel, TBS path: Tbsi_Context_Create → Tbsi_GetDeviceInfo (version==2 required) → Tbsip_Submit_Command (0xc8-byte command).

---

## VTable indirect callers

**Target writer fn: `0x0042b650`** (the only broker-writer A3 of broker `0x004d4660`).

- Pointer slot in .rdata: `0x004b19a4` (slot 17 at offset `0x44` from table head `0x004b1960`)
- Scan window: `[0x004b1900, 0x004b1a00)`

**32-bit pointer-value hits:**
- `0x004b1960` (table head) @ `0x00428a2c` (.text) — 1 hit
- `0x0042b650` (target fn) @ `0x004b19a4` (.rdata) — 1 hit
- `0x004b19a4` (slot 17) — **0** hits in code

**`FF 15 <disp32>` sites with disp32 in window:** none.
**Register loads of candidate table-head VAs:** none.
**Indirect-call sites matching slot-17 pattern:** **0**.

**Verdict:** No chain reaches a named detection trigger via the simple load+call pattern. The real call flows through a more obfuscated construct — SIB-indexed table load, VMProtect-wrapped dispatch, run-time computed pointer, or a function-pointer imported into another binary (likely bdll's injected code calling back into svc via shared-memory IPC).

---

## Watchdog pattern

**Service body span:** `0x425570..0x428150`. **Main pipeline loop:** `0x4257a0..0x4276b0`.

**Inside body:**
- Direct `CreateThread` sites: **0**
- Indirect wrapper calls: **0**
- `WaitForSingleObject*` / `WaitForMultipleObjects*` / `Sleep*`: **0**
- `QueryServiceStatus*` / `OpenServiceW` / `ControlService`: **0**
- `OpenProcess` / `GetExitCodeProcess`: **0**
- `CreateTimerQueueTimer` / `SetWaitableTimer` / `SetTimer`: **0**
- `SetEvent` / `CreateEvent`: **0**

The body is a **blocking dequeue + 13-stage transform + single-dispatch loop** that drains work-items produced by a sibling pipe-reader thread.

**Global CreateThread caller context (outside body), 3 enclosing fns:**

| caller fn | CT call VA | lpStart | role | wait timeouts |
|-----------|------------|---------|------|---------------|
| `0x00413e20` | `0x00413e60` | `0x413df0` | thread_start_shim trampoline | - |
| `0x00432194` | `0x0043251c` | `0x432cb0` | WORKER | - |
| `0x004924c5` | `0x0049250c` | `0x4925e0` | WORKER | - |

Watchdog cadence is set by **per-thread worker loops**, not by timer-driven health check inside the body. Driver's running state is NOT polled by the body; validated once during installation / startup and assumed live for service lifetime.

---

## Winsock call catalog + fns disasm

**83 Winsock FF 15 call sites across 24 Winsock imports.**

| import | caller count |
|--------|--------------|
| `WSAGetLastError` | 16 |
| `closesocket` | 11 |
| `htons` | 8 |
| `recv` | 5 |
| `ntohs` | 5 |
| `setsockopt` | 5 |
| `socket` | 4 |
| `send` | 3 |
| `WSASetLastError` | 3 |
| `getsockname` | 3 |
| `bind` | 3 |
| `getsockopt` | 2 |
| `WSAIoctl` | 2 |
| `connect` | 2 |
| `select` | 2 |
| `getpeername` | 1 |
| `WSAStartup` | 1 (@ `0x44a475`) |
| `WSACleanup` | 1 (@ `0x44a490`) |
| `htonl` | 1 (@ `0x45a53f`) |
| `listen` | 1 (@ `0x45a5a9`) |
| `accept` | 1 (@ `0x45a5ea`) |
| `ioctlsocket` | 1 (@ `0x45c49b`) |
| `getaddrinfo` | 1 (@ `0x4611b2`) |
| `freeaddrinfo` | 1 (@ `0x4612dd`) |

**Required-preservation callers:**
- `WSAStartup` @ `0x44a475`
- `socket` @ `0x44934c`, `0x45480d`, `0x45a509`, `0x45a5be`
- `connect` @ `0x44986a`, `0x45a5d6`
- `send` @ `0x43e1a5`, `0x447f30`, `0x45a628`
- `recv` @ `0x43a67e`, `0x447dbe`, `0x447e64`, `0x448229`, `0x45a641`

**35 svc functions call WS2_32 imports.** Notable:
- `0x47f69f` (2907 B) — IAT: htons, ntohs; strings: `"A:%s/%s"`, `"W:Kerberos"`, `"A:AcquireCredentialsHandle"`, `"A:Failed to acquire credentials."`, `"A:InitializeSecurityContext"` — SSPI wrapper.
- `0x449967` (1417 B) — IAT: WSAGetLastError, bind, getsockname, htons, ntohs; `"A:Couldn't bind to interface '%s'"`, `"A:getsockname() failed with errno %d: %s"`, `"A:bind failed with errno %d: %s"`.
- `0x4495d2` (894 B) — IAT: WSAGetLastError, connect; `"A:sa_addr inet_ntop() failed with errno "`.
- `0x447ef3` (205 B) — IAT: WSAGetLastError, send; `"A:Send failure: %s"`.
- `0x447e03` (237 B) — IAT: WSAGetLastError, recv; `"A:Recv failure: %s"`.
- `0x448ec3` (573 B) — IAT: WSAGetLastError, getpeername, getsockname.
- `0x438cb0` (272 B) — closesocket wrapper with magic `0xbab1e` and `[ebx+0xe6]` flag check.
- `0x43a263` (1245 B) — recv wrapper (0xd8-byte stack frame, /GS cookie).

9 callers of `__WSAFDIsSet` (@ `0x45da62`, `0x45da7b`, `0x45da94`, `0x45daa8`, `0x45dac1`, `0x45dad5`, `0x45ddbc`, `0x45ddd2`, `0x45dde9`) — `select()`-style FD-set checks used by `0x45da1a` / `0x45dd64`.

---

## Worker 432CB0 carve

**Fn `0x00432cb0`** — carved end `0x00432d10` (96 B / 39 insns). Used as `CreateThread.lpStartAddress` @ call site `0x0043251c` (inside caller fn `0x00432194`).

**Full disasm:**
```asm
0x00432cb0  push ebp
0x00432cb3  push ebx/edi/esi, sub esp 8
0x00432cb9  esi = [ebp+8]                     ; CreateThread lpParameter
0x00432cbc  /GS cookie load: eax = [0x4d2340] ^ ebp
0x00432cc6  edi = ctx[0]                      ; handle
0x00432cc8  ecx = ctx[4]                      ; indirect target fn ptr
0x00432ccb  ebx = ctx + 8                     ; 0x200-byte inline buffer
0x00432cce  call [0x4cb9d8]                   ; __guard_dispatch_icall_fptr (CFG)
0x00432cd4  push &local[-0x14]                ; arg5 out: bytes_processed
0x00432cd8  push 0x200                        ; arg4: buffer length
0x00432cdd  push ebx                          ; arg3: &ctx[8]
0x00432cde  push 1                            ; arg2: flag=1
0x00432ce0  push edi                          ; arg1: ctx[0] handle
0x00432ce1  call ecx                          ; validated indirect dispatch
0x00432ce3  ctx[0x208] = eax                  ; status/return
0x00432ce9..0d09  /GS cookie check, epilog, ret 4
```

**Role: CFG-guarded single-shot callback trampoline.** NOT a work-queue consumer / pipe reader / telemetry sender / state synchronizer. Does not reach any of the 6 ReadFile-caller fns via E8-rel32.

Semantics delegated through the caller-supplied `ctx[4]` fn ptr; invoked with fixed 5-arg shape `(ctx[0], 1, &ctx[8], 0x200, &outlen)`; thread exits with `eax=0`.

`[0x4cb9d8]` is NOT a static-IAT entry — it is `__guard_dispatch_icall_fptr` (MSVC `/guard:cf`), initialised by the loader to `ntdll!LdrpValidateUserCallTarget` or to a pass-through stub.

---

## Workitem format + opcode handlers

**Work-item record: 0x24 B (stride 0x24).** Iterator in EAX, `add eax, 0x24` at `0x4257a0`.

**Opcode switch table** — primary dispatch is NOT a byte-opcode switch (confirmed Stage 71). `[rec+0x00]` is dereferenced as DWORD (buffer-pointer field, 48 DWORD reads, not byte compares). Main loop is a **straight-line per-record pipeline** applying 13 stages to every record.

**Stage 60 observed cmp/imm anchors in loop (not opcode dispatch — bounds checks for SSO/heap thresholds):**
- `0x00` compared `[esi+0xf0]` / `[esi+0x108]` je sites (null-check branches)
- `0x0f` compared `ecx`/`edx` ja (SSO cutoff)
- `0x10` compared many `[esi+N]` fields jb (bounds guards)
- `0x20` compared `ecx` jae (vector/stride bounds)
- `0xfff` compared `eax` jb (heap-size threshold)
- `0x1000` compared `edx`/`eax` jb (heap-size threshold)

**Producer sites (stores INTO record slots):**
- `0x0042755a byte ptr [edi], 0`
- `0x00426dee / 0x0042754c dword ptr [eax+0x10 / edi+0x10], 0`
- `0x004273f9 dword ptr [ecx+0x18], 0`
- `0x00427400 dword ptr [ecx+0x1c], 0`
- `0x00427407 dword ptr [ecx+0x20], 0`
- `0x00427553 dword ptr [edi+0x14], 0xf` (SSO sentinel)

**Consumer sites:** `[eax]`, `[edi]`, `[ecx+4]`, `[eax+8]`, `[edi+0x18]`, `[edi+0x14]`.

**Key callees (total 111 direct/IAT calls in body):** `0x44c724` (33), `0x44c6f4` (22), `0x4049e0` (17), `0x402b50` (12), `0x485720` (11), `0x414430` (4), `0x4139f0` (3), `0x428150` (2), `0x428c30` (2), `0x416d10` (1), `0x413440` (1 — DISPATCHER_24), `0x40a2a0` (1 — LOGGER), `0x428fc0` (1), `0x495efa` (1).

**Record-to-event ratio: 1:1** — one work-item record = one telemetry event.

---

## Top 50 fns full disasm summary

Function #1 `0x434e00` — 1975 insns, 5000 B. Opens with a mutex-protected pointer-deref pattern: loads `[0x4d2298]` and `[0x4d22a0]` indirectly via `[0x4cb9d8]` (CFG guard), calls via register. Allocation-length check against `0x7a1200` (8,000,000 — allocator max). Returns status codes `0x1b` / `0x2b`. Called indirectly from the detection pipeline.

Function 50 is sized ~760 B; mix spans the main-loop handlers, SEH-wrapped parsers, service installer bodies, and crypto wrappers already enumerated in other sections.

---

## Native fn list

**4872 native functions** in svc — simple fns without obfuscation or direct API usage. Sampling of early fns:

`0x401000, 0x401006, 0x4010f1, 0x401110, 0x401114, 0x401180, 0x401266, 0x401280, 0x401480, 0x401487, 0x401500, 0x401506, 0x401a62, 0x401b87, 0x401bb1, 0x401bd1, 0x401bf1, 0x401c10, 0x401c40, 0x401c60`

Range coverage spans `0x401000..0x4a9baa` — essentially every .text region has entries. Pipeline stages (`0x4049e0`, `0x402b50`, `0x414430`, `0x413440`, `0x4139f0`, `0x413df0`, `0x413e20`, `0x40a2a0`), service body entries (`0x41aa00`, `0x41ab80`, `0x41acef`, `0x41ab8f`, `0x41bb70`, `0x41acff`, `0x41c3b0`), stager (`0x4246f0`), SCM body (`0x42b650`), shared-section creator (`0x4243c0`) — all appear in the native list.

---

## Orphan big fns

**219 orphan functions (0 static callers, size > 500 B).** Reached only via VMProtect indirect dispatch or as entry points.

Top orphans by size:
- `0x48e551` — 7248 B, 26 out (large crypto path, 0xcf8-byte stack frame, `[ebp - 0x1d0]..` arrays)
- `0x484356` — 5066 B, 0 out
- `0x4aa768` — 3656 B, 27 out
- `0x455ed9` — 3571 B, 76 out (24 string refs)
- `0x462a30` — 3440 B, 51 out (47 string refs)
- `0x44b8dd` — 3120 B, 7 out
- `0x45f453` — 3101 B, 83 out (18 string refs) — top orchestrator
- `0x458ce5` — 2923 B, 58 out
- `0x40b936` — 2910 B
- `0x47f69f` — 2907 B (2 IAT, 21 strings — SSPI wrapper per above)
- `0x4639dc` — 2612 B (8 IAT, 16 strings — schannel certificate chain)
- `0x403d20` — 2436 B
- `0x435bc0` — 2399 B
- `0x402106` — 2052 B
- `0x402c96` — 1997 B
- `0x407a09` — 1879 B — RECORD_BUILDER + 1 (ErrRpt reader)
- `0x486e79` — 1805 B
- `0x443dba` — 1790 B
- `0x45e6a2` — 1758 B
- `0x41b106` — 1739 B — SCM `OpenSCManagerW`+`CloseServiceHandle` wrapper
- `0x432194` — 1083 B (7 IAT) — WORKER-thread container (parent of `0x432cb0`)

---

## String + IAT fns

**76 svc functions have both string refs AND IAT imports** — richest static-analysis targets.

Highlights:
- `0x407a09` (1879 B) — `GetSystemTimeAsFileTime`; `"W:Software\EasyAntiCheat_EOS"`, `"W:ErrRpt_ServiceState"`, `"W:ErrRpt_LastInitTime"`, 23 more `ErrRpt_*`.
- `0x41b106` (1739 B) — `CloseServiceHandle`, `OpenSCManagerW`, `GetLastError`, `Sleep`; `"W:EasyAntiCheat_EOS"`, `"W:Provides security for online multiplayer games."`, `"W:Easy Anti-Cheat (Epic Online Services)"`.
- `0x41bb76` (886 B) — service error paths; `"A:Access to registry denied"`, `"A:setup_error.error_registry"`, `"W:EasyAntiCheat_EOS"`, `"W:GetServiceImagePathByType failed with "`.
- `0x424423` (221 B) — CreateEventW+LocalFree+MapViewOfFile; the three `Global\EasyAntiCheat_EOSEvent*` names.
- `0x428513` (600 B) — `CreateServiceW`, `StartServiceW`, `GetLastError`; `"W:EasyAntiCheat_EOSSys"` ×2, `"W:StartService failed with %i."`, `"W:OpenSCManager failed with %i."`, `"W:CreateService failed with %i."`.
- `0x42b656` (569 B) — `RegisterServiceCtrlHandlerExW`, `SetServiceStatus`, `GetLastError`, `GetModuleFileNameW`; `"W:EasyAntiCheat_EOS"`.
- `0x42d9aa` (562 B) — `RegCloseKey`, `RegOpenKeyExW`, `GetLastError`; `"W:Software\EasyAntiCheat_EOS"`, `"W:RegOpenKeyEx failed with %i"`.
- `0x402956` (362 B) — WinHttp dynamic resolution; `"A:winhttp.dll"`, `"A:WinHttpGetIEProxyConfigForCurrentUser"`, `"A:WinHttpOpen"`, `"A:WinHttpGetProxyForUrl"`.
- `0x4251e2` (398 B) — `RegOpenKeyExW`, `RegSetValueExW`, `RegCloseKey`; `"W:OpaqueKeyBlob"` (TPM key storage).
- `0x431f56` (574 B) — `GetCurrentProcessId`, `GetModuleHandleW`, `QueryDosDeviceW`; `"W:ntdll.dll"`, `"A:NtQuerySystemInformation"`, `"A:NtQueryObject"`.
- `0x417546` (554 B) — `LoadLibraryW`+`GetProcAddress`+`GetSystemDirectoryW`; `"W:wintrust.dll"`, `"W:crypt32.dll"`, `"A:WinVerifyTrust"`.
- `0x41ca29` (422 B) — `ShellExecuteExW` self-elevation; `"W: --elevated"`.
- `0x41f5ef` (245 B) — `MoveFileW`; `"W:EasyAntiCheat_Setup.exe.tmp"`.
- `0x4a4549` (519 B) — codepage check (`"W:utf8"`).

---

## All crypto callsites

**15 crypto API callsite patterns. Non-NCrypt crypto uses direct `FF 15` calls:**

| API | IAT | direct | trampolines | trampoline callers |
|-----|-----|--------|-------------|---------------------|
| `CryptAcquireContextW` | `0x4cc1b4` | 3 | 0 | — |
| `CryptCreateHash` | `0x4cc1b8` | 2 | 0 | — |
| `CryptDecodeObjectEx` | `0x4cc2fc` | 1 | 0 | — |
| `CryptDestroyHash` | `0x4cc1bc` | 2 | 0 | — |
| `CryptGenRandom` | `0x4cc1c0` | 1 | 0 | — |
| `CryptGetHashParam` | `0x4cc1c4` | 4 | 0 | — |
| `CryptHashData` | `0x4cc1c8` | 2 | 0 | — |
| `CryptQueryObject` | `0x4cc300` | 1 | 0 | — |
| `CryptReleaseContext` | `0x4cc1cc` | 4 | 0 | — |
| `CryptStringToBinaryW` | `0x4cc304` | 1 | 0 | — |

**NCrypt/TPM crypto uses trampolines:**

| API | IAT | direct | trampoline VA | trampoline callers |
|-----|-----|--------|---------------|---------------------|
| `NCryptOpenStorageProvider` | `0x4cc244` | 0 | `0x4afdf0` | 1 (`0x425113`) |
| `NCryptImportKey` | `0x4cc240` | 0 | `0x4afdf6` | 1 (`0x425178`) |
| `NCryptFreeObject` | `0x4cc23c` | 0 | `0x4afdfc` | 5 (`0x425186`, `0x425225`, `0x42522d`, `0x42539a`, `0x4253a2`) |
| `NCryptExportKey` | `0x4cc238` | 0 | `0x4afe02` | 2 (`0x4251b4`, `0x42520d`) |

---

## All IAT thunk callers

**25 thunks, 19 imports with 1+ caller via thunk.**

Top thunks:
- `WS2_32.dll!__WSAFDIsSet` — 9 callers (`0x45da62..0x45dde9` series)
- `ncrypt.dll!NCryptFreeObject` — 5 callers (per above)
- `ncrypt.dll!NCryptExportKey` — 2 callers (per above)
- `KERNEL32.dll!K32GetProcessImageFileNameW` — 2 callers (`0x42542a`, `0x42847c`)
- `VERSION.dll!VerQueryValueW` — 2 callers (`0x42a356`, `0x42a39d`)
- `SHELL32.dll!SHGetKnownFolderPath` — 2 callers (`0x431a7a`, `0x431dea`)
- `tbs.dll!Tbsip_Context_Close` — 2 callers (`0x433b66`, `0x433c7a`)

Single-caller thunks include all remaining TPM TBS calls (`Tbsip_Submit_Command` @ `0x433af2`, `Tbsip_Cancel_Commands` @ `0x433b87`, `Tbsi_Context_Create` @ `0x433c3f`, `Tbsi_GetDeviceInfo` @ `0x433c52`), SCM security APIs (`ConvertStringSecurityDescriptorToSecurityDescriptorW` @ `0x4243f1`, `ConvertStringSidToSidW` @ `0x43140b`), and process enumeration (`K32EnumProcesses` @ `0x428414`, `K32GetModuleFileNameExW` @ `0x4328c1`).

**NCryptOpenStorageProvider** trampoline @ `0x4afdf0` called once @ `0x425113` with `"Microsoft Platform Crypto Provider"` as `pszProviderName`. **NCryptImportKey** @ `0x425178` imports blob from `0x4be094`. **NCryptExportKey** calls export with blob format `0x4be0c4`.
