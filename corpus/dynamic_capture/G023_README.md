# G023 -- Detection-vector probe matrix (dynamic)

Gap G023 (LOW, dynamic-trace, 8h) from
`AUDIT_2026-12-05_MASTER_GAP_REPORT.md`: empirically test each EAC
detection vector by firing benign surrogate behaviors and recording
what the EAC telemetry pipeline flags.

Files in this harness (all under `C:\Users\user\Downloads\eac\dynamic_capture\`):

| File | Role |
|---|---|
| `G023_run.bat` | Double-click entry; forwards to the PS1 orchestrator. |
| `G023_probe_matrix.ps1` | Main orchestrator -- admin-elevated. Snapshots, ETW, probes, reversal. |
| `G023_probe_core.py` | Python helper -- raw ctypes syscalls, JSON on stdout. |
| `G023_README.md` | This file. |

Output lands under `output\G023_<yyyyMMdd_HHmmss>\`.

---

## 1. What the harness captures

Five probes fire sequentially. Each one targets a specific detection
surface catalogued in `ATTACK_TREE_DETECTION_MODEL.md`:

| Probe | Surface | Primary evidence source |
|---|---|---|
| **P1** | **D3** adll preflight 28-entry driver-name blacklist. Script registers two kernel services (one with a random name, one with the blacklist name `WinPmem`) pointing at the signed `null.sys`. No driver actually loads -- the registry entries alone probe whether adll scans the service DB or only `EnumDeviceDrivers`. | `DETECTION_driver_blacklist.md` Sec 5 |
| **P2** | **D4d** ObReg `PsProcessType` classification. Script opens a handle to Fortnite with `PROCESS_VM_READ` and records whether the handle is granted and whether the access mask was stripped. `CORRECTIONS.md` Sec 4 says D4d is audit-only; P2 is the first-order check that the correction still holds. | `DETECTION_injection_prevention.md` Sec 2.4 + `CORRECTIONS.md` Sec 4 |
| **P3** | **D2** eac_usermode stub slot 0 (`NtAllocateVirtualMemory` hook). Script calls `NtAllocateVirtualMemory` on itself for `0x1000` RW, enumerates its own loaded modules first so you can see whether the stub is actually mediating the call. On an uninjected process the call lands raw on ntdll -- the probe reports that as the finding. | `EAC_USERMODE_STUB_ALL_TRAMPOLINES.md` Slot 0 |
| **P4** | **D2** eac_usermode stub slot 1 (`NtReadVirtualMemory` hybrid allow/veto/synth). Script opens Fortnite with `PROCESS_VM_READ` and reads one page from `0x140000000` (Fortnite image base per dossier). Interpretation: `MZ` at offset 0 means raw read passed; all-zero means synth-return; `STATUS_ACCESS_DENIED` means veto. | `EAC_USERMODE_STUB_ALL_TRAMPOLINES.md` Slot 1 |
| **P5** | **D13** adll anti-debug probes + driver `KdDebuggerEnabled` test. Script calls `NtQuerySystemInformation(SystemKernelDebuggerInformation=0x23)` and `NtQueryInformationProcess(ProcessDebugPort=7)` on itself. Read-only by default. Opt-in `-EnableDebugOptIn` plus an interactive confirmation flips `bcdedit /debug on` -- see the reversal section below. | `ADLL_ANTIDEBUG_PROBE_TRACE.md` |

In parallel, the orchestrator runs an **ETW kernel trace** over the
probe window (`Microsoft-Windows-Kernel-Process`, `-Kernel-Registry`,
`-Kernel-File`, all keywords/all levels), snapshots `driverquery`
output pre/post, snapshots `sc query` pre/post, snapshots the probe's
own module list pre/post, and for each probe diffs the byte tails of
`anticheatlauncher.log` and `service.log` so any new EAC telemetry
event lands in a per-probe delta file.

---

## 2. Prerequisites

- Windows 10/11 x64 (tested on 10.0.19045). Script reads
  `(Get-CimInstance Win32_OperatingSystem).BuildNumber` into the
  pre-snapshot.
- **Administrator** -- the script exits with code 2 otherwise.
  Required for `sc.exe create/delete`, `logman -ets`, and the raw
  `NtQuerySystemInformation` call.
- **Python 3.9+** on PATH (python.exe or py.exe). Zero third-party
  Python packages -- only `ctypes` + stdlib. Override with
  `-Python "<absolute path>"`.
- **EAC log paths exist at defaults**:
  - `%APPDATA%\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\anticheatlauncher.log`
  - `%APPDATA%\EasyAntiCheat\service.log`

  If yours differ (different EOS product / deployment ID), override
  with `-AnticheatLauncherLog` and `-ServiceLog`.
- **Fortnite phase requirements**:
  - P1 is most informative WITH Fortnite running (adll preflight
    runs on game launch; you need to launch the game between P1 start
    and `P1WaitSeconds` expiry for the preflight scan to see the
    planted services).
  - P2 and P4 require the game to be running. If the game is not
    running the probes self-skip with `reason=game_not_running`.
  - P3 and P5 run with or without the game.

**MANDATORY SAFETY**: You **must** be in Fortnite's Private match,
Creative Island, Lego mode, offline splash, or main-menu. Not in any
ranked / public matchmaking session. `-IAmInPrivateOrOffline` is the
confirmation switch. Without it the script refuses to run and exits
with code 3. This is Sam's job -- the script cannot tell what mode
you're in.

---

## 3. How to run

```bat
rem simplest run -- admin cmd/powershell
C:\Users\user\Downloads\eac\dynamic_capture\G023_run.bat -IAmInPrivateOrOffline

rem skip probes individually
G023_run.bat -IAmInPrivateOrOffline -SkipP1 -SkipP5

rem change P1 wait to catch a game launch you'll do by hand
G023_run.bat -IAmInPrivateOrOffline -P1WaitSeconds 120

rem opt in to the reboot-required P5 mutation (must confirm interactively)
G023_run.bat -IAmInPrivateOrOffline -EnableDebugOptIn
```

Typical wall time, with Fortnite already running and default
`-P1WaitSeconds 30`:

- P1: ~30 s (the wait dominates)
- P2: <1 s
- P3: <1 s
- P4: <1 s
- P5 read-only: <1 s
- Pre/post snapshots: ~2-5 s each (driverquery is the slow one)
- ETW stop + `tracerpt` ETL->XML: ~5-30 s (depends on event volume)

Total: ~45-90 s. With `-P1WaitSeconds 120` and ETW stop time, allow
3 min.

---

## 4. Output layout

```
C:\Users\user\Downloads\eac\dynamic_capture\
  output\
    G023_20261205_073014\
      results.json                       <-- authoritative summary
      pre_snapshot.json
      debug_state_pre.json
      modules_self_pre.json
      modules_self_post.json
      driver_list_pre.csv
      driver_list_post.csv
      service_list_pre.txt
      service_list_post.txt
      anticheatlauncher_delta_P1.log     (log bytes appended during P1)
      anticheatlauncher_delta_P2.log
      anticheatlauncher_delta_P3.log
      anticheatlauncher_delta_P4.log
      service_delta_P1.log
      service_delta_P2.log
      service_delta_P3.log
      service_delta_P4.log
      etw_all.etl                        (raw ETW trace)
      etw_all.xml                        (tracerpt XML)
```

`results.json` is the one file a reviewer (or the next agent) should
read -- it embeds the pre snapshot, every probe's core output + log
delta + human-readable interpretation, and the post snapshot (file
sizes, ETW trace path).

---

## 5. What "detection triggered" looks like per probe

**P1** -- `results.probes.P1_driver_service_db.saw_error_forbidden_driver = true`
means adll's preflight matched one of the planted service entries and
emitted `launcher_error.error_forbidden_driver`. Cross-check
`anticheatlauncher_delta_P1.log` for the exact localized line. The
expected baseline finding (hypothesized in `DETECTION_driver_blacklist.md`
Sec 5) is **false** -- preflight enumerates only loaded drivers, not
the SCM registry. Flipping this expectation is the P1 outcome of
interest.

**P2** -- `results.probes.P2_openprocess_vm_read.core.handle_valid = true`
with `last_error = 0`. If `handle_valid = false` the ObReg callback
is stripping access rights contrary to `CORRECTIONS.md` Sec 4 -- a
dossier regression to investigate.

**P3** -- `results.probes.P3_ntallocatevirtualmemory_self.core.eac_usermode_stub_loaded`
tells you whether the probe process was injected. If `false` the
`NtAllocateVirtualMemory` call bypassed the stub entirely -- use
Frida (`G017_eossdk_anticheat_trace.js` neighbor) or a stub-manual-map
harness to inject and rerun P3 to see the mediated path.

**P4** -- `results.probes.P4_ntreadvirtualmemory_game.core.interpretation`
is the probe's own labeled outcome:
- `raw_read_mz_dos_header` -- stub not present, call hit ntdll, MZ
  magic bytes came back. This is the common finding when the probe
  process is not stub-injected.
- `synth_return_zero` -- stub present, slot 1 chose the allow+zero
  branch. 0x1000 bytes of 0x00 came back.
- `access_denied_veto` -- slot 1 chose the veto branch (or D4d's
  ObReg callback stripped PROCESS_VM_READ after P2).

**P5** -- `results.probes.P5_kernel_debug_probe.core.SystemKernelDebuggerInformation`
reports `KernelDebuggerEnabled` + `KernelDebuggerNotPresent`. On a
clean machine: `Enabled=false, NotPresent=true`. To force a positive
detection, pass `-EnableDebugOptIn` + reboot (see section 6 for
reversal).

---

## 6. Risks and reversal

**Nothing in this harness is irreversible.** Explicit reversals:

| Thing the script does | Reversal | Automatic? |
|---|---|---|
| `sc create G023probe<rand> type= kernel binPath= null.sys start= disabled` | `sc delete G023probe<rand>` | **yes** (unconditional `finally` block in P1) |
| `sc create WinPmem type= kernel binPath= null.sys start= disabled` (only if no pre-existing WinPmem service) | `sc delete WinPmem` | **yes** (unconditional `finally` block in P1, SKIPPED if the service pre-existed) |
| `logman create trace G023_<ts> -ets` + updates | `logman stop G023_<ts> -ets` | **yes** (end-of-script) |
| `NtAllocateVirtualMemory` 0x1000 on self | `NtFreeVirtualMemory(..., MEM_RELEASE)` | **yes** (end of P3) |
| `OpenProcess` + `CloseHandle` | `CloseHandle` | **yes** (end of P2 / P4) |
| `bcdedit /debug on && /dbgsettings local` (**opt-in only** behind `-EnableDebugOptIn` + typed confirmation) | run `bcdedit /debug off && bcdedit /dbgsettings serial debugport:1 baudrate:115200 && shutdown /r /t 0` **before** re-launching Fortnite | **manual**. The script prints the reversal command; you must run it. |

**Operational risks:**

- **P1 service-entry collision**: if a `WinPmem` service already exists
  on your box, the script DOES NOT touch it (detects via `sc.exe query
  WinPmem` first, then skips plant + skips the paired `sc delete`).
  `results.probes.P1_driver_service_db.blacklist_preexisted = true`
  flags the case. The random-name service is always safe because the
  name is per-run UUID-ish.
- **P2 / P4 EAC telemetry**: EAC WILL log the OpenProcess + Nt* calls
  if its driver + stub are live. These events feed the game's
  anti-cheat scoring. **Do not run this during matchmaking** -- the
  warning gate (section 2) enforces the opt-in.
- **P5 bcdedit mutation**: `bcdedit /debug on` is boot-persistent. If
  you let the machine reboot before running the reversal, EAC will
  refuse to launch on subsequent sessions until you do. The script
  prints the three-command reversal and will not mutate without
  typed confirmation.
- **ETW trace file size**: `Microsoft-Windows-Kernel-File` is loud.
  A 90 s run typically writes ~50-500 MB of ETL. If disk is tight,
  pass `-SkipETW`.
- **Zero network footprint**. The script does NOT phone home, does
  NOT upload HWID, does NOT upload process lists. Every byte written
  lands under `output\G023_<ts>\` on the same disk. `driver_list_*.csv`
  contains your installed driver filenames and signing company
  strings; `modules_self_*.json` contains probe-process module paths;
  neither leaves this directory.

---

## 7. Parameters reference

| Param | Default | Purpose |
|---|---|---|
| `-IAmInPrivateOrOffline` | off | **Required**. Confirmation that you are not in matchmaking. |
| `-Python <path>` | auto-resolve | Override the Python interpreter. |
| `-SkipETW` | off | Skip the ETW kernel trace. Reduces disk use. |
| `-SkipP1` .. `-SkipP5` | off | Skip individual probes. |
| `-EnableDebugOptIn` | off | Enable the P5 bcdedit mutation path (requires typed `yes-flip-the-flag` confirmation; reboot required to actually fire). |
| `-P1WaitSeconds <int>` | 30 | How long to leave the planted service entries in place before diffing logs + cleanup. Raise to ~120 if you plan to launch Fortnite by hand during the wait. |
| `-GameProcess <name>` | `FortniteClient-Win64-Shipping_EAC_EOS.exe` | Target process for P2/P4. |
| `-GameImageBase <hex>` | `0x140000000` | Base VA for P4 to read from. Overridden if you see `raw_read_nonzero_noMZ` in P4 (the actual image base may differ for your build). |
| `-AnticheatLauncherLog <path>` | `%APPDATA%\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\anticheatlauncher.log` | Log file to diff. |
| `-ServiceLog <path>` | `%APPDATA%\EasyAntiCheat\service.log` | Second log file to diff. |

---

## 8. Which gaps this harness intentionally does NOT close

G023 is a probe-matrix harness, not a full corpus. It does not fire:

- **D1** 24-rule `.text` signature DB -- P1's signed-null.sys surrogate
  won't match any of the 24 patterns. Covered separately by
  `DRIVER_24_RULE_SIG_DB.md` + static byte evidence.
- **D5** `CmRegisterCallbackEx` 11 subkey filter -- probe would need
  `RegSetValueEx` on `AppInit_DLLs` etc; deliberately omitted because
  those writes are harder to reverse than service-registry entries.
- **D6a-d** minifilter operations -- probing would need `IRP_MJ_CREATE`
  with specific `FileInformationClass` values on a file in a
  monitored directory; currently no clean private directory set is
  catalogued. Follow-up gap.
- **D7/D9/D10** HWID surface -- cannot fire a surrogate (hardware
  identifiers are stable). P5's `probe_debug` is the only
  hardware-ish probe here.
- **D8** TPM identity -- needs `tbs.dll` + attestation flow; out of
  scope for a probe matrix.
- **D17** VMP `MEM_HASH_SCAN` chains -- these are passive hashers
  over regions the caller hands in; surrogating is meaningless
  without an injector in the hashing process.

A follow-up `G023_v2` could add surrogates for D5 (AppInit_DLLs write
+ rollback) and D6b (`NtSetInformationFile` rename over a watched
extension). For this gap close we hold the surface to five probes
with byte-verified reversals.
