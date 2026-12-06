# G028 — Dump the DACL on `\Device\EasyAntiCheat_EOS` while the driver is live

**Goal.** Capture the security descriptor on the live EAC driver's device
object so that the handler table in `EAC_MASTER_DOSSIER.md §15` can be
annotated with the one fact static reverse cannot prove: **which SIDs can
even reach `IRP_MJ_CREATE` on `\Device\EasyAntiCheat_EOS`**.

Static reverse confirms the device is created via `IoCreateDeviceSecure`
with an SDDL argument baked into `EasyAntiCheat_EOS.sys`, and
`EAC_MASTER_DOSSIER.md §15.1` lists "LocalSystem + service token
`GENERIC_ALL` only" as inferred. This gap exists because the SDDL literal
sits inside the driver's VMProtect-mutated `.rdata` and cannot be carved
out without stepping the VM. The DACL on the *instantiated* device
object, however, is readable by anyone the DACL grants `READ_CONTROL` —
and the kernel itself will produce the authoritative bytes on demand via
`NtQuerySecurityObject`, so a runtime query byte-verifies the final
effective SDDL regardless of how the literal was obfuscated at build
time.

---

## What the kit contains

| File | Role |
|---|---|
| `G028_dump_dacl.py`             | Pure-ctypes Python. Opens the device three ways (access = 0, `READ_CONTROL`, `READ_CONTROL \| ACCESS_SYSTEM_SECURITY`) against two paths (`\\.\EasyAntiCheat_EOS`, `\\?\GLOBALROOT\Device\EasyAntiCheat_EOS`), calls `GetKernelObjectSecurity`, converts to SDDL with `ConvertSecurityDescriptorToStringSecurityDescriptorW`, resolves every SID via `LookupAccountSidW`, writes JSON + text + raw SD bytes. |
| `G028_wait_and_capture.ps1`     | PowerShell orchestrator. Self-elevates via `Start-Process -Verb RunAs`, polls `sc query EasyAntiCheat_EOSSys` until state = `RUNNING` (configurable timeout), snapshots `driverquery /v` and `sc qc`, invokes the dumper, logs the full session via `Start-Transcript`. |
| `G028_run.bat`                  | Double-click entry point. Delegates to the `.ps1` with `-ExecutionPolicy Bypass`. |

All outputs land in `C:\Users\user\Downloads\eac\dynamic_capture\`. No
network traffic. No third-party dependencies (ctypes ships with CPython;
`sc.exe` / `driverquery.exe` ship with Windows).

---

## Scope — what is byte-verified in advance

Repo cross-references that pin the target names used by the scripts:

* Service / driver subkey: **`EasyAntiCheat_EOSSys`**
  (`EAC_IDENTIFIERS.md:70`, `EAC_IPC_ARCHITECTURE_CRACKED.md:130`,
   `EAC_MASTER_DOSSIER.md:335,345,347`, `LIVEDUMP_CONSOLIDATED_ANALYSIS.md:47`).
* Device object name: **`\Device\EasyAntiCheat_EOS`**
  (`CORRECTIONS.md:107`, `EAC_MASTER_DOSSIER.md:539,611,627`,
   `FULL_EAC_DUMP_NOV22_2026_v2.md:134`).
* User-mode symlink: **`\\.\EasyAntiCheat_EOS`**
  (`EAC_IPC_ARCHITECTURE_CRACKED.md:64,94,144`,
   `EAC_MASTER_DOSSIER.md:324`,
   `EAC_USERMODE_STUB_ANALYSIS.md:78,155`,
   `EAC_USERMODE_STUB_IPC_DISPATCHER.md:318`).
* Expected DACL shape (inferred, to be confirmed by this capture):
  `D:P(A;;GA;;;SY)(A;;GA;;;<ServiceSID>)` — `EAC_MASTER_DOSSIER.md:611`.

---

## Prerequisites

1. **Windows 11 x64** (or Windows 10 1809+, which has
   `ConvertSecurityDescriptorToStringSecurityDescriptorW` and `sc.exe`).
2. **Python 3.9+** reachable as `python.exe` or `py.exe` on PATH, or at
   one of the standard install roots the `.ps1` searches
   (`%LOCALAPPDATA%\Programs\Python\Python31x\python.exe`,
    `C:\Python31x\python.exe`). Override with `-PythonExe <path>`.
3. **Administrator** elevation. The `.ps1` self-elevates if the current
   shell is not; UAC fires once. Elevation is required because:
   * `sc query`, `sc qc`, and `driverquery /v` on driver services
     require Administrator in Windows 11 when the service is not
     user-interactive.
   * `ACCESS_SYSTEM_SECURITY` on the device handle (used to retrieve the
     SACL and mandatory label) requires `SeSecurityPrivilege`, which is
     only present in the elevated token.
4. **The game must be running — or at least the EAC launcher** — so
   that `EasyAntiCheat_EOSSys.sys` has been loaded and `DriverEntry` has
   called `IoCreateDeviceSecure`. The driver is a demand-start kernel
   service (`sc config "EasyAntiCheat_EOS" start= demand` per
   `ADLL_ALL_PLAINTEXT_STRINGS.md:383`); it does not exist as a kernel
   object until the launcher triggers `StartService`.
5. **No third-party downloads.** All tools (`sc.exe`, `driverquery.exe`,
   `powershell.exe`, CPython's `ctypes`) ship with the OS or an existing
   Python install.

---

## How to run

### Option A — one-click

```
C:\Users\user\Downloads\eac\dynamic_capture\G028_run.bat
```

1. `cmd.exe` launches, invokes the `.ps1`.
2. The `.ps1` detects it is not elevated, relaunches itself via UAC.
3. Elevated session waits up to **10 minutes** for the driver to enter
   `RUNNING` state. While it waits, start Fortnite (or whatever EAC
   title triggers the driver).
4. On `RUNNING`, the Python dumper runs and writes the reports.

### Option B — manual, from an already-elevated PowerShell

```
cd C:\Users\user\Downloads\eac\dynamic_capture
.\G028_wait_and_capture.ps1 -TimeoutSec 1800 -PollMs 1000
```

### Option C — driver already loaded, skip the wait

```
.\G028_wait_and_capture.ps1 -NoWait
```

### Option D — python directly (driver already loaded, already elevated)

```
python G028_dump_dacl.py C:\Users\user\Downloads\eac\dynamic_capture
```

### Parameters

| Flag | Default | Meaning |
|---|---|---|
| `-TimeoutSec` | 600 | How long to wait for the driver to start. |
| `-PollMs`     | 2000 | Poll interval on `sc query`. |
| `-NoWait`     | off | Skip the wait entirely; dump immediately. |
| `-PythonExe`  | auto | Explicit path to `python.exe`. |
| `-ServiceName`| `EasyAntiCheat_EOSSys` | Override if a variant ever ships. |

---

## How long it takes

| Phase | Wall time |
|---|---|
| Self-elevation + transcript setup | < 1 s |
| Wait for driver (if game not yet live) | user-controlled — poll overhead ~0 ms |
| Driver transition `STOPPED → RUNNING` detected | within `-PollMs` of launcher's `StartService` |
| `sc query` / `sc qc` / `driverquery /v` fingerprint | 1–3 s |
| Python dump (6 CreateFile+GetKernelObjectSecurity attempts, SDDL conversion, SID resolution) | < 1 s |
| **Total active time once driver is up** | **~3–5 s** |

The script exits on its own after writing output; press any key to
close the elevated window.

---

## Output

All files land next to the scripts:
`C:\Users\user\Downloads\eac\dynamic_capture\`.

| File | Contents |
|---|---|
| `G028_dacl_<yyyymmdd_HHmmss>.json` | Full structured report. One `probes[]` entry per (path, access) combo with win32 error code + decoded text; a `summary` block for the first successful probe containing parsed owner / group / DACL ACEs / SACL / mandatory label with each SID resolved to `DOMAIN\Name` + SID use kind; raw self-relative SD bytes as hex. |
| `G028_dacl_<yyyymmdd_HHmmss>.txt`  | Plain-text human summary — path, SDDL, SD control flags, owner, group, DACL ACE table, SACL, mandatory label. Mirrors what gets printed to stdout. |
| `G028_dacl_<yyyymmdd_HHmmss>.bin`  | Raw self-relative `SECURITY_DESCRIPTOR` bytes exactly as returned by `GetKernelObjectSecurity`. Re-parsable with any tool that speaks `PSECURITY_DESCRIPTOR` (e.g. Sysinternals `AccessChk`, `Get-Acl` on a reconstituted byte stream, Windows SDK `ConvertSecurityDescriptorToStringSecurityDescriptorW`). |
| `G028_session_<yyyymmdd_HHmmss>.log` | Full `Start-Transcript` of the elevated shell session — argv, service states, dumper stdout. |

**Expected DACL shape** (per `EAC_MASTER_DOSSIER.md:611`, to be
confirmed by this capture):

```
O:SYG:SYD:P(A;;GA;;;SY)(A;;GA;;;<EasyAntiCheat_EOSSys-service-SID>)
```

Reading guide:

* `O:SY` / `G:SY` — Owner / Group = `NT AUTHORITY\SYSTEM` (SID
  `S-1-5-18`).
* `D:P` — DACL is **protected**: inheritance disabled, exactly these
  ACEs apply.
* `(A;;GA;;;SY)` — Allow SYSTEM `GENERIC_ALL`.
* `(A;;GA;;;<svc-SID>)` — Allow the per-service SID from
  `NT SERVICE\EasyAntiCheat_EOSSys` (`S-1-5-80-<hash>`) `GENERIC_ALL`.
  The `S-1-5-80-*` hash is derived via
  `DeriveServiceSid("EasyAntiCheat_EOSSys")` and is resolvable via
  `sc.exe showsid EasyAntiCheat_EOSSys`.

If the captured SDDL diverges — e.g. an additional ACE for
`BUILTIN\Administrators`, an `S-1-5-11` (`Authenticated Users`) ACE, or
no `P` (protected) flag — update `EAC_MASTER_DOSSIER.md §15` and promote
the entry from `[inf]` to `[byte-verified]`.

---

## Risks & reversibility

**None of the actions below mutate kernel state.**

| Action | Effect | Reversible? |
|---|---|---|
| `CreateFileW(\\.\EasyAntiCheat_EOS, READ_CONTROL)` | Triggers the driver's `IRP_MJ_CREATE` handler with a null I/O stack access-check against the device SD. On success returns a handle; on failure returns an err code and no state change. The driver's per-EPROCESS auth check in `EAC_FINAL_DOSSIER.md:73` only engages on `IRP_MJ_DEVICE_CONTROL`, never on the bare open. | Immediate — handle closed via `CloseHandle` before the script exits. |
| `GetKernelObjectSecurity` | Pure read through `NtQuerySecurityObject`. Does not interact with the driver's dispatch table. | N/A — read-only. |
| `sc query` / `sc qc` / `driverquery /v` | Reads SCM state; no `ChangeServiceConfig`, no `StartService`, no `ControlService`. | N/A — read-only. |
| `Start-Transcript` | Writes the elevated PowerShell session log to the output dir. | Delete the file when done. |

**No calls to `DeviceIoControl`.** The scripts never issue IOCTLs, so
the handler table at `0x22E00F` / `0x22E04B` / … is never reached and no
anti-cheat detections fire on IOCTL misuse.

**No file writes outside the output dir.** Every path is anchored in
`C:\Users\user\Downloads\eac\dynamic_capture\` via
`Split-Path -Parent $MyInvocation.MyCommand.Path` and the `out_dir`
argument passed to Python.

**No network traffic.** Neither script resolves a hostname, opens a
socket, or shells out to `curl`, `Invoke-WebRequest`, `pip`, etc.

**EAC detection surface.** Opening the device with `READ_CONTROL` is the
same syscall that Sysinternals `WinObj`, `Handle`, `Process Explorer`,
and `AccessChk` make when a user enumerates device DACLs. EAC drivers
historically have not treated this as a cheat indicator (it would
false-positive every Microsoft defender tool). The dump is nonetheless
timestamped; if a false-positive ban did occur it would correlate with
the transcript time.

**Irreversible operations: none.** No system file is modified, no
service is reconfigured, no registry key is written. There is nothing
to undo.

---

## Troubleshooting

* **"The system cannot find the file specified." (err 2) on every
  probe.** The driver is not loaded. Confirm with
  `sc query EasyAntiCheat_EOSSys` — if `STATE : 1 STOPPED` or the
  service does not exist, start Fortnite (or whichever EAC title) and
  re-run with `-NoWait` once the game is up, or let the wrapper poll.

* **"Access is denied." (err 5) on `CreateFileW`.** The DACL excludes
  the caller. This is itself a valid finding — record the err code and
  the identity of the calling token (`whoami /all`), then re-run from
  an elevated prompt impersonating SYSTEM via `PsExec -s -i` if that
  additional data point is needed.

* **`GetKernelObjectSecurity` returns err 122 (`INSUFFICIENT_BUFFER`)**
  on an 8 KB-plus SD. The dumper retries with a doubling buffer up to
  64 KB; beyond that the error is reported verbatim in the JSON.

* **`sc.exe` returns 5 (access denied) under elevation.** Some
  group-policy locked-down hosts restrict `sc query` on kernel drivers
  to LocalSystem. Workaround: run under `psexec -s -i`, or query via
  `Get-Service EasyAntiCheat_EOSSys` from the same elevated shell
  (the `.ps1` prints both so you can cross-check).

* **UAC prompt denied.** The `.ps1` exits without running and leaves no
  transcript, since elevation happens before `Start-Transcript`.
  Re-launch and accept.

---

## Verification checklist for the resulting dossier

Promote `G028` from `[inf]` to `[byte-verified]` only after:

1. At least one probe in `G028_dacl_*.json` has
   `"result": "ok"` and `"sddl"` non-null.
2. The SDDL's owner SID is resolved by `LookupAccountSidW` (not a bare
   `S-1-...` string). If resolution fails, mark the dossier line
   `[byte-SDDL, unresolved-SID]` and note the failure in `NOTES.md`.
3. Every ACE in the parsed DACL is cross-checked against the handler
   table in `EAC_MASTER_DOSSIER.md §15` — any ACE granting `GENERIC_ALL`
   to a principal **other than** `NT AUTHORITY\SYSTEM` or the
   `EasyAntiCheat_EOSSys` service SID gets its own dossier entry.
4. The raw `G028_dacl_*.bin` is checked into the repo alongside the
   `.json` so later re-parsing is byte-reproducible.
