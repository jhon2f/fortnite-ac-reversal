# G020 — ETW stub-load capture + caller-RIP resolver hook

**Gap:** How does `eac_usermode_*.dll` land in protected processes, and what
RIP ranges does the resolver at `0x180001659` classify as trusted?

This folder is the dynamic-only counterpart to the static work in
`EAC_USERMODE_STUB_ANALYSIS.md`. Everything here is read-only against the
OS at rest; the only artifacts are files under `.\captures\`.

## Files

| File | Role |
|---|---|
| `G020_capture_image_load_etw.ps1` | Start/stop an ETW session on `Microsoft-Windows-Kernel-Process` filtered to image-load + process events, then tracerpt + XML-grep to CSV. |
| `G020_find_stub_processes.ps1` | Enumerate every live process that currently has `eac_usermode_*.dll` mapped. |
| `G020_hook_resolver_frida.js` | Frida payload. Hooks `stub+0x1659` (the resolver) with onEnter/onLeave logging caller RIP, caller module, handle argument, returned PID; also hooks all 8 Nt* trampoline bodies for NTSTATUS (allow/deny). |
| `G020_hook_resolver_frida.py` | Python driver for the JS. Scans the stub PE on disk, derives the 8 trampoline RVAs from the per-module hooker body (lea pattern), picks a target (`--pid`, `--name`, `--spawn`, or `--test-harness`), streams events to JSONL. |
| `G020_parse_resolver_hits.py` | Reduces JSONL to `*.caller_hist.csv`, `*.api_status.csv`, `*.api_by_caller.csv`. |
| `G020_run_all.bat` | Orchestrator wrapping the whole flow. |

## Prerequisites

- **Admin shell required** (ETW `Microsoft-Windows-Kernel-Process` is a kernel
  provider; `logman create trace ... -ets` needs SeSecurityPrivilege).
- EAC must have run on this machine at least once so the rotating stub copies
  live in `C:\Windows\System32\eac_usermode_*.dll`. Verified today:
  `eac_usermode_{167843594496242,2969293106727,359545614811,458736112379,485212454814}.dll`
  — all byte-identical, SHA256 `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`.
- Python 3 with `frida` (17.26.4 verified), `frida-tools`, and `pefile`
  (2024.8.26 verified). Both are already on this box per the
  `C:\Users\user\Downloads\Claudeee\Claude\Workspace\CLAUDE_NOTES.md`
  environment probe.
- Windows-native: `wpr`, `logman`, `wevtutil`, `tracerpt` are all in `C:\Windows\System32\`.
  No third-party installer needed for the ETW half.
- **No third-party downloads** are required. Everything used here ships with
  Windows 11 + the already-installed Python environment.

## What each script captures

### `G020_capture_image_load_etw.ps1`

Provider: `Microsoft-Windows-Kernel-Process` (`{22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}`)
with keyword bitmask `0x50` (ImageLoad + Process).

Events collected:
- **Event ID 5** — `ImageLoad` (classic).
- **Event ID 10** — the alternative `LoadImage` tasking id used on recent
  Win11 builds. Both are kept in the raw ETL; the CSV export filters the
  `ImageName` column for `eac_usermode_[0-9]+\.dll`.

Columns in the exported CSV: `SystemTime, EventID, PID, TID, ImageName,
ImageBase, ImageSize, ImageCheckSum, TimeDateStamp, SignatureLevel,
SignatureType`.

This is what answers the first half of the gap: **which processes map the
stub, when, at what base, with which signature level** (expect
`SignatureLevel=8` / `SignatureType=4` = Microsoft-signed path, since the
stub is DigiCert-RSA4096-signed by Epic — per `CLAUDE_NOTES.md` sec turn 9).

### `G020_find_stub_processes.ps1`

Standalone enumerator. Use it any time between game sessions to see which
PIDs currently host the stub. Output columns: `PID, ProcessName, ExePath,
StubName, StubPath, StubBase, StubSize, StubEntryPoint, Source`.

PPL / protected processes (lsass, Fortnite post-EAC-init) show up with
empty `StubBase` and `Source = tasklist (protected)` — you cannot read
their module list without SeDebugPrivilege and a non-PPL caller, but the
stub name alone is enough to confirm injection.

### `G020_hook_resolver_frida.{js,py}`

**Static disassembly of `0x180001659` performed against the stub on disk:**

```
0x180001659: push     rsi
0x18000165a: sub      rsp, 0x50
0x18000165e: mov      rsi, rcx               ; save handle arg
0x180001661: mov      rax, qword ptr [rip + 0x29d0]
0x180001668: test     rax, rax
0x18000166b: jne      0x1800016d6            ; cached GetProcessId -> tail
0x18000166d: movabs   rax, 0x6449737365636f  ; "ocessId\0"
0x180001677: mov      qword ptr [rsp + 0x25], rax
0x18000167c: movabs   rax, 0x65636f7250746547 ; "GetProce"
0x180001686: mov      qword ptr [rsp + 0x20], rax
0x18000168b: mov      rcx, qword ptr [rip + 0x29c6]   ; cached ntdll handle
0x180001692: test     rcx, rcx
0x180001695: jne      0x1800016c0            ; cached -> skip LoadLibrary
0x180001697..1800016b1: build L"ntdll.dll" + call 0x1800018c4 (LoadLibraryW)
0x1800016c0: lea      rdx, [rsp + 0x20]      ; name = "GetProcessId"
0x1800016c5: call     0x180001953            ; GetProcAddress
0x1800016ca: mov      qword ptr [rip + 0x2967], rax   ; cache fnptr
0x1800016d1: test     rax, rax
0x1800016d4: je       0x1800016e2            ; failed -> return 0
0x1800016d6: mov      rcx, rsi               ; arg0 = handle
0x1800016d9: call     rax                    ; GetProcessId(handle)
0x1800016e1: ret
```

So `0x180001659` itself is a **lazy GetProcessId wrapper** — it takes a
process handle in `rcx` and returns its PID. The "classifies as trusted"
behaviour the gap description refers to is **not inside this function**;
it is the use of the returned PID + the caller's own return-address RIP
by the eight ntdll-hook trampolines (RVAs `0x20e3, 0x2207, 0x22ff, 0x23f7,
0x250e, 0x25ea, 0x26d9, 0x27f6` — byte-verified today, each starts with
the same `push r15 / r14 / r13 / r12 / rsi` prologue).

That is why the Frida payload hooks **both**:

- The resolver itself — one row per call with `(callerRip, callerModule,
  callerRva, handleArg, returnedPid)`.
- The 8 trampolines — one row per call with `(api, callerRip, callerModule,
  callerRva, ntstatus)`.

Correlating those two streams on `tid` + `tsEnter` is what produces the
live allow/deny matrix the gap asks for.

### `G020_parse_resolver_hits.py`

Three reductions per input JSONL:
- `*.caller_hist.csv` — `caller_module, call_count, distinct_rvas_sample`.
  This is the direct answer to "which RIP ranges" — each row is a module
  that called the resolver, with up to 8 sampled offsets inside it.
- `*.api_status.csv` — `api, ntstatus, hit_count`. Per-API NTSTATUS
  distribution. STATUS_SUCCESS = allowed; STATUS_ACCESS_DENIED / other
  non-zero = denied-by-stub.
- `*.api_by_caller.csv` — `api, caller_module, ntstatus, hit_count`. The
  cross-matrix.

## Prerequisite-free quick dry run

Before you play a real session, confirm the pipeline with the test harness:

```powershell
# admin shell
cd C:\Users\user\Downloads\eac\dynamic_capture
.\G020_capture_image_load_etw.ps1 -Action Start

# in another admin shell, spin up the harness (loads a stub copy inside
# rundll32 under your own token -- no PPL in the way)
python .\G020_hook_resolver_frida.py --test-harness --duration 15

# back in the first shell
.\G020_capture_image_load_etw.ps1 -Action Stop
python .\G020_parse_resolver_hits.py .\captures\eac_resolver_hits_*.jsonl
```

Expected rundll32 behaviour: process spawns, stub's DllMain runs, DllMain
calls `0x180001659` at least once (for each enumerated module via
`PEB_LDR_DATA` walk), rundll32 then errors out because the stub has no
`G020TestEntry` export. The exit is clean. Rundll32 lifetime < 2 seconds.

## Full capture against a real Fortnite session

```cmd
cd C:\Users\user\Downloads\eac\dynamic_capture
G020_run_all.bat
```

Then follow the prompts. The orchestrator will:

1. Start the ETW trace.
2. Pause until you have Fortnite in the main menu.
3. Dump the current stub hosts and let you pick a target. The two useful
   choices on a running game:
   - **PID**: pick one of the `FortniteClient-Win64-Shipping_EAC_EOS.exe`,
     `FortniteBootstrapper.exe`, `EasyAntiCheat_EOS.exe` PIDs. lsass.exe
     and the protected shipping EXE will refuse attach; pre-PPL helpers
     will accept it.
   - **spawn `<path to FortniteClient-Win64-Shipping_EAC_EOS.exe>`** —
     Frida will spawn it suspended so the hook is live before DllMain
     and before the driver flips the process to protected. **Admin + the
     usual EpicGamesLauncher auth flow still apply**; use this path when
     you want to see the very first resolver call of the session.
4. Keeps running until you press a key in the orchestrator window.
5. Stops the ETW session and exports CSV.
6. Reduces every `.jsonl` under `.\captures\` to the three per-file CSVs.

### How long

- ETW capture: trace file grows at ~2 MB per minute of normal desktop
  activity; add ~10-30 MB for the first Fortnite boot (image-loads burst).
  Default max buffer: 512 MB. Trace file size is bounded; nothing will fill
  the disk.
- Frida hook: initial attach + JS load + 8 Interceptor.attach completes in
  well under one second. Steady-state overhead on the hooked process:
  negligible for the resolver (nanosecond-scale function), noticeable but
  non-fatal for high-rate Nt*VirtualMemory calls (expect < 1% CPU on top
  of EAC's existing hook overhead).
- Reduction: `G020_parse_resolver_hits.py` on a 50k-event JSONL finishes
  in under a second.

## Output locations (all under `.\captures\`)

| Artifact | Producer |
|---|---|
| `eac_image_loads_<ts>.etl` | ETW raw (tracerpt input) |
| `eac_image_loads_<ts>.xml` | tracerpt decoded |
| `eac_image_loads_<ts>.csv` | Image-load rows filtered to `eac_usermode_*.dll` |
| `eac_process_map_<ts>.csv` | One-shot pid->image path snapshot at Start time |
| `eac_stub_hosts_<ts>.csv` | Live stub hosts at the moment the enumerator ran |
| `eac_resolver_hits_<pid>_<ts>.jsonl` | Raw Frida event stream |
| `eac_resolver_hits_<pid>_<ts>.caller_hist.csv` | Resolver call histogram by caller module |
| `eac_resolver_hits_<pid>_<ts>.api_status.csv` | Per-API NTSTATUS distribution |
| `eac_resolver_hits_<pid>_<ts>.api_by_caller.csv` | Cross-matrix |

## Irreversible operations / risk register

- **None are irreversible.** The ETW session is a user-mode logger instance;
  Stop removes it cleanly. No kernel driver installed. No registry writes.
  No files touched outside `.\captures\`.
- Frida attach uses user-mode injection (`CreateRemoteThread` + payload
  mapping) on targets you have access to; it cannot touch PPL / protected
  targets that the EAC driver has already locked. In that case the attach
  returns an error and no changes have been made to the target.
- The test-harness path spawns a child `rundll32.exe` that exits within
  ~2 s — nothing persistent.
- Process enumeration queries (`Get-Process.Modules`, `tasklist /m`) are
  read-only. They may surface in ProcessHacker-style telemetry as "handle
  opened to process X" but create no durable state.

## What this does NOT answer

- **How the driver actually delivers the stub into the target process** —
  the ETW trace shows the image-load event and its loader stack, but if the
  driver maps the stub with `MmMapViewOfSection` directly into the target's
  VAD tree (bypassing `LdrLoadDll`), the image-load notification still fires
  (that is kernel-level `PsSetLoadImageNotifyRoutine` mechanics) but the
  user-mode loader stack will show kernel-transition frames with no module
  context. Compare the resulting stack against `LdrpLoadDll` (DLL side-load)
  vs. `MiMapViewOfSection` (manual map) to decide.
- **The game-process half of the whitelist** once EAC flips the process
  to a protected / PPL state. For that path, use the `--spawn` option so
  the hook is in before the flip; past the flip, Frida attach will fail and
  you need either a kernel debugger or a WPP / ETW consumer running inside
  the driver's own output channel (out of scope for this gap).

## Consumer-of-output next steps

Once you have `*.caller_hist.csv` + `*.api_by_caller.csv` from one or more
real sessions:

1. Caller modules that appear with ONLY `STATUS_SUCCESS` across all 8 APIs
   = trusted (whitelisted). Add them to a trusted-module list in the
   dossier.
2. Caller modules with a mix of SUCCESS and STATUS_ACCESS_DENIED =
   per-call allow/deny (handle-based or arg-based checks downstream).
3. Caller modules with NEVER-SUCCESS on the memory-write/read APIs (Nt
   Read/Write/Allocate/Protect) and SUCCESS on neutral ones (Query/Flush)
   = classic cheat-surface shape. These are the modules the stub is
   actively blocking.

The CSV format is intentionally spreadsheet-friendly so you can pivot
by module or by API without re-parsing.
