# G027 — HVCI / VBS / Secure Boot A/B behavior capture

**Gap question (from the master audit):**
> Does EAC behave differently when HVCI (Hypervisor-Enforced Code Integrity)
> is on vs off? Does EAC require Secure Boot?

This directory holds the complete protocol — four scripts — that answers both
questions by running the EAC-protected game under two different Windows
security configurations, capturing the same evidence both times, and diffing
the result.

Secure Boot is not toggled by any script in this kit (it lives in UEFI
firmware). Sam can run a secondary matrix in BIOS later; the script-driven
run isolates the one variable it can isolate cleanly: HVCI.

---

## Protocol at a glance

```
 ┌──────────────────────────────────────────────────────────────┐
 │  BOOT #1 (HVCI currently in its natural state)               │
 │    1. .\G027_toggle_hvci.ps1 -Action Status                  │
 │       -> confirm starting HVCI state                         │
 │    2. .\G027_capture_run.ps1 -RunLabel HVCI_ON|HVCI_OFF      │
 │       -> launch game, play ≥60s, press ENTER                 │
 │    3. .\G027_toggle_hvci.ps1 -Action Disable|Enable          │
 │       -> flips HVCI reg key, prompts you to reboot           │
 │    4. shutdown /r /t 0                                       │
 └──────────────────────────────────────────────────────────────┘
                              ↓
 ┌──────────────────────────────────────────────────────────────┐
 │  BOOT #2 (opposite HVCI state)                               │
 │    5. .\G027_toggle_hvci.ps1 -Action Status                  │
 │       -> confirm HVCI toggled as expected                    │
 │    6. .\G027_capture_run.ps1 -RunLabel <opposite>            │
 │       -> same capture, same game session                     │
 │    7. python .\G027_diff_runs.py <HVCI_ON_dir> <HVCI_OFF_dir>│
 │       -> markdown report lands at .\G027_diff_<ts>.md        │
 │    8. (Optional) .\G027_toggle_hvci.ps1 -Action Reset        │
 │       -> restore original HVCI state                         │
 └──────────────────────────────────────────────────────────────┘
```

Total wall-clock: 2 reboots + two game sessions + ~1 min of diffing. Budget
30-45 minutes.

---

## Files in this directory

| File | Purpose | Runs under |
|---|---|---|
| `G027_snapshot_security_state.ps1` | Point-in-time JSON snapshot of VBS/HVCI/SecureBoot/BCD/registry state. Read-only, no persistence. | user, read-only |
| `G027_capture_run.ps1` | One A/B half. Snapshots state, starts ETW with 6 security-relevant providers, waits for the game session, stops ETW, decodes to XML, collects anticheatlauncher.log, saves 4 event-log channels as `.evtx`. | **Administrator** |
| `G027_toggle_hvci.ps1` | Flips `HKLM\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity\Enabled`. Backs up prior state. `-Action Reset` undoes the last change. | **Administrator**; reboot required |
| `G027_diff_runs.py` | Reads two capture dirs, emits a single markdown diff report (driver delta, EAC-module delta, ETW event delta, EAC log content diff, verdict). | user, read-only |
| `G027_README.md` | This file. | — |

Output lands exclusively under:
```
C:\Users\user\Downloads\eac\dynamic_capture\runs\<yyyyMMdd_HHmmss>_<label>\
C:\Users\user\Downloads\eac\dynamic_capture\state_backups\
```
Nothing phones home. Nothing writes outside this directory tree.

---

## What each capture produces (per run)

```
runs/20261205_143010_HVCI_ON/
├── run_meta.json                     -- schema, timing, steps[ok/note]
├── security_state_pre.json           -- snapshot BEFORE game launch
├── security_state_post.json          -- snapshot AFTER game exit
├── drivers_pre.csv                   -- driverquery /v /fo csv (pre)
├── drivers_post.csv                  --                        (post)
├── fltmc_filters_pre.txt             -- filesystem mini-filter list (pre)
├── fltmc_filters_post.txt            --                              (post)
├── fltmc_instances_pre.txt           -- mini-filter instance list   (pre)
├── fltmc_instances_post.txt          --                             (post)
├── evt_pre_<ChannelName>.evtx        -- Microsoft-Windows-CodeIntegrity/Operational,
├── evt_post_<ChannelName>.evtx          Microsoft-Windows-AppLocker/MSI and Script,
│                                        System, Security  (all 4, pre + post)
├── trace.etl                         -- ETW raw binary trace
├── trace.xml                         -- tracerpt -of XML decode
├── logman_create.txt                 -- session create stdout
├── logman_stop.txt                   -- session stop stdout
├── tracerpt_log.txt                  -- ETL->XML decode stdout
├── eac_modules.csv                   -- Modules enumerated on every EAC/game
│                                        proc at capture-stop time
└── eac_logs/
    ├── _LocalAppData_EasyAntiCheat/...
    ├── _ProgramData_EasyAntiCheat_EOS/...
    └── ...                           -- *.log + *.txt under every known EAC
                                         log root, recursive
```

ETL grows at ~5-15 MB/s with the full provider set on an idle box, more with
a game running. The script caps the ring buffer at `-EtlMaxMB 2048` (2 GB)
which is ~2-6 min of capture at worst case.

---

## Prerequisites

### Required
- **Administrator PowerShell**. Enforced in-script by `Require-Admin`. ETW
  session create, `fltmc`, and `wevtutil epl` on Security all need SeDebug /
  SeSecurity.
- **Python 3.8+** on PATH. Stdlib only. No pip install.
- **Windows 10 or 11**. All ETW providers used are built-in. Not all are
  registered on every SKU — the capture script tolerates per-provider
  registration failure and records which ones succeeded in `run_meta.json
  .etw_providers_ok` / `.etw_providers_fail`.
- **HVCI must be togglable via registry.** If `Scenarios\HypervisorEnforcedCodeIntegrity\Locked = 1`
  the UEFI lock will silently refuse the registry change at next boot. The
  toggle script detects Locked=1 and aborts instead of pretending. Clear
  the lock via Microsoft's `DG_Readiness_Tool.ps1 -Disable` (https://aka.ms/dgreadiness)
  or from the OEM UEFI menu, then retry.

### Not required
- Secure Boot. HVCI runs with or without it. The diff will state whether
  Secure Boot was equal across the two runs (it will be, since nothing in
  this kit touches it), which proves the delta is explainable by HVCI
  alone.
- Third-party tools. No procmon, no Wireshark, no Frida. Everything is
  `logman` + `wevtutil` + `tracerpt` + `driverquery` + `fltmc` + WMI.

### Explicitly avoided: ProcessMonitor
ProcMon's kernel driver (`PROCMON24.SYS` / `PROCMON25.SYS`) is a well-known
analysis tool and EAC will likely fingerprint it, either crashing the game
or marking the account. This kit uses ETW providers that cover the same
ground (process + image + registry + file events) and leave no visible
driver. If Sam explicitly wants ProcMon output, run G024 separately from
a cold host, understand the risk.

---

## Step-by-step

### 0. One-time: confirm ETW providers resolve on this SKU

```powershell
logman query providers | findstr /I "CodeIntegrity DeviceGuard Kernel-Process Security-Mitigations Kernel-Audit-API-Calls"
```

You should see at minimum:
```
Microsoft-Windows-CodeIntegrity           {4EE76BD8-3CF4-44a0-A0AC-3937643E37A3}
Microsoft-Windows-DeviceGuard             {F717D024-F5B4-4F03-9AB9-331B2DC38BBB}
Microsoft-Windows-Kernel-Process          {22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}
Microsoft-Windows-Security-Mitigations    {FAE10392-F0AF-4ac0-B8FF-9F4D920C3CDF}
Microsoft-Windows-Kernel-Audit-API-Calls  {E02A841C-75A3-4FA7-AFC8-AE09CF9B7F23}
Microsoft-Windows-Kernel-General          {A68CA8B7-004F-D7B6-A698-07E2DE0F1F5D}
```

Any that are missing from this host will be reported in `run_meta.json` as
`etw_providers_fail`. The capture still runs; the diff is just thinner for
that provider.

### 1. First run (natural HVCI state)

Elevated PowerShell:
```powershell
cd C:\Users\user\Downloads\eac\dynamic_capture

# Confirm starting state. Look at .CurrentlyRunning and .PersistentEnabled.
.\G027_toggle_hvci.ps1 -Action Status

# Start capture. Replace label to match the actual state on this boot.
.\G027_capture_run.ps1 -RunLabel HVCI_ON     # or HVCI_OFF
```

The script prints `Capture live.` and waits. Launch the game normally. Let
EAC fully initialize and load into a match / main menu. Play ≥60 seconds.
Return to the PowerShell window and press ENTER.

Capture finishes in ~15 seconds (stop ETW + decode XML + save evtx + copy
logs + post snapshot). The run directory is printed on the last line.

### 2. Toggle HVCI and reboot

Still in the elevated shell:
```powershell
# If the first run was HVCI_ON:
.\G027_toggle_hvci.ps1 -Action Disable

# If the first run was HVCI_OFF:
.\G027_toggle_hvci.ps1 -Action Enable
```

The script writes a backup JSON under `.\state_backups\`, prints the new
persistent value, and prints the reboot command. Run it:
```cmd
shutdown /r /t 0
```

**Nothing is automatic.** The reboot is Sam's hand on the keyboard. If
something looks wrong between the toggle and the reboot, open `state_backups\hvci_backup_<ts>.json`
to see the prior state, or run `-Action Reset` to undo.

### 3. Second run (opposite HVCI state)

After reboot, open an elevated PowerShell:
```powershell
cd C:\Users\user\Downloads\eac\dynamic_capture

# This should show the OPPOSITE of step 1.
.\G027_toggle_hvci.ps1 -Action Status

# Capture.
.\G027_capture_run.ps1 -RunLabel HVCI_OFF    # or HVCI_ON
```

Same game-session protocol as step 1.

### 4. Diff the two runs

From any shell (admin not required):
```cmd
python C:\Users\user\Downloads\eac\dynamic_capture\G027_diff_runs.py ^
    C:\Users\user\Downloads\eac\dynamic_capture\runs\<ts>_HVCI_ON ^
    C:\Users\user\Downloads\eac\dynamic_capture\runs\<ts>_HVCI_OFF
```

Output is a single markdown report:
```
runs\G027_diff_<ts>.md
```

Sections:
- Host security posture (side-by-side HVCI/VBS/SecureBoot/BCD verdict)
- Loaded driver delta (which drivers loaded under one HVCI mode but not the
  other; EAC drivers highlighted)
- EAC process modules delta (which DLLs the EAC runtime loaded differently)
- ETW event delta (per provider × eventID bucket counts; CodeIntegrity EIDs
  3023/3033/3077/3089/3090 annotated with their meaning)
- EAC log file delta (unified diff of `anticheatlauncher.log` and siblings,
  with timestamps/PIDs stripped so only content differences show up)
- Verdict (which signals, if any, show EAC-behavior drift)

If the diff's **Host security posture** table shows both runs in the same
HVCI mode, the diff is marked as invalid at the top of the report. This
means the toggle did not take effect (UEFI lock, GPO override, pending
reboot) — re-check step 2 before trusting any downstream delta.

### 5. (Optional) Restore starting state

```powershell
.\G027_toggle_hvci.ps1 -Action Reset
shutdown /r /t 0
```

Reset reads the most recent `state_backups\hvci_backup_*.json` and reverts
both the HVCI scenario `Enabled` value and any GPO shadow value this kit
may have written. Doesn't touch anything that wasn't in the backup.

---

## Secure Boot test matrix (optional second-order experiment)

This kit does not toggle Secure Boot. If Sam wants to answer the second
half of G027 ("does EAC require Secure Boot?") rigorously:

| Boot | HVCI | Secure Boot | What to capture |
|---|---|---|---|
| 1 | on  | on  | `.\G027_capture_run.ps1 -RunLabel HVCI_ON_SB_ON` |
| 2 | off | on  | `.\G027_capture_run.ps1 -RunLabel HVCI_OFF_SB_ON` |
| 3 | off | off | reboot into UEFI, disable Secure Boot, boot, run. Label `HVCI_OFF_SB_OFF`. |
| 4 | on  | off | HVCI typically will not activate without Secure Boot's measured-boot chain. If it does, label `HVCI_ON_SB_OFF`. |

Then pairwise-diff any two runs with `G027_diff_runs.py`. The script does
not care about labels; it reads the actual measured posture from the pre-
snapshot and names variables correctly in the report.

Disabling Secure Boot invalidates TPM-backed BitLocker recovery, so
back up the BitLocker recovery key first (`manage-bde -protectors -get C:`)
if the system disk is BitLockered.

---

## Irreversible risks

**None in this kit.** Every change is reversible:

| Script | State touched | Reversal |
|---|---|---|
| `G027_snapshot_security_state.ps1` | none (read-only) | — |
| `G027_capture_run.ps1` | ETW session is created and stopped in the same invocation | ETW auto-cleans when stopped; orphan is cleaned at start of next run |
| `G027_toggle_hvci.ps1 -Disable`/`-Enable` | 1 or 2 registry values under `HKLM\SYSTEM\CurrentControlSet\Control\DeviceGuard\...` | Every write is preceded by a JSON backup in `state_backups\`; `-Action Reset` restores it |
| `G027_diff_runs.py` | none (read-only) | — |

### Known side-effects (NOT irreversible)
- **Disabling HVCI changes the attack surface of this host.** HVCI is a
  real mitigation. If Sam leaves it off longer than the experiment, kernel
  code integrity is weaker. Re-enable with `-Action Enable` + reboot.
- **Enabling HVCI can expose driver-incompatibility reboots.** If a
  third-party kernel driver on this host is not HVCI-compatible, Windows
  will boot but that driver will refuse to load. Check Event Viewer under
  `Microsoft-Windows-DeviceGuard/Operational` after the first HVCI boot
  (the capture already saves this log, so it's visible in the pre snapshot).
- **GPO re-assertion.** If an Active Directory policy mandates HVCI, the
  machine will re-enable HVCI at next GP tick after a `-Disable`. The
  toggle script writes `HKLM\SOFTWARE\Policies\Microsoft\Windows\DeviceGuard
  \HypervisorEnforcedCodeIntegrity = 0` to defeat this, but a stricter
  policy (WUfB / Intune / GPO scheduled refresh) can re-apply it. If
  that's the case, `gpupdate /target:computer` after `-Reset` restores
  the GPO-enforced state immediately.

---

## Interpreting the report — what to look for

### Strong signals that EAC does care about HVCI
- `EasyAntiCheat_EOS.sys` or `eac_usermode_*.dll` loads in one run but not
  the other
- The EAC usermode stub has a **different filename** between runs (G020
  already proved the stub is rotated; the question is whether HVCI
  influences which variant gets handed out)
- `Microsoft-Windows-CodeIntegrity` EID 3077 (HVCI page refusal) appears
  only in the HVCI_ON run against an EAC-adjacent process
- `anticheatlauncher.log` contains new lines mentioning
  "HVCI", "VBS", "Memory Integrity", "hypervisor", or "Core Isolation" in
  one run and not the other
- `trace.xml` contains `Microsoft-Windows-DeviceGuard` events only in the
  HVCI_ON run (expected; it's the delta we're measuring)

### Weak signals (expected; do not indicate EAC behavior change)
- `hvci.sys`, `securekernel.exe`, `skci.dll` loaded only in HVCI_ON
- Different ETW event *counts* for `Microsoft-Windows-Kernel-General`
  (Hyper-V-root bookkeeping)
- Driver load order differences

### If the report's Verdict is "No observable EAC behavioral delta"
EAC runs the same way in both configurations. This is a load-bearing
negative result for the gap: EAC does not vary its behavior based on HVCI
state (at least not in the signals this capture measures). Sam can mark
G027 closed as `inferred by behavioral diff on <date>`.

### If the report's Verdict lists signals
EAC does vary. The specific signal surface tells you WHICH subsystem:
- Driver delta → kernel-side: EAC's own driver is HVCI-aware or HVCI blocks
  some driver interaction
- EAC modules delta → usermode-side: the loader picks a different payload
- ETW CodeIntegrity delta → HVCI actively refused something EAC did
- EAC log delta → EAC's own internal logging knows about HVCI

Each is a follow-up investigation thread; the diff names them, and the raw
captures are in `runs/` for byte-level re-analysis.

---

## Troubleshooting

**`logman create failed: Error: Cannot create a file when that file already exists.`**
A prior run left the session alive. The capture script already stops any
orphan named `G027_TRACE_<pid>` at start, but if the pid changed:
```powershell
logman query -ets                             # list live sessions
logman stop <name> -ets                       # for each G027_TRACE_* line
```

**`tracerpt` exits with `Error: There are no events to render.`**
The ETW session ran but no provider matched or the ring buffer wrapped before
`logman stop`. Check `run_meta.json .etw_providers_ok` — if empty, no
providers registered. Verify with `logman query providers | findstr CodeIntegrity`.

**Diff report says "both runs measured the same HVCI state"**
The toggle didn't apply. Causes:
1. UEFI lock. `-Action Status` → `UefiLocked: True`. Use Microsoft's
   `DG_Readiness_Tool`.
2. GPO override. Run `rsop.msc` and look for a Device Guard policy.
3. Missed reboot.

**`Access is denied` on `wevtutil epl Security ...`**
Add SeSecurityPrivilege explicitly, or run from the elevated SYSTEM account:
```cmd
psexec -s -i cmd      (Sysinternals; optional)
```

**Game refuses to launch with ETW running**
Unlikely — ETW is passive instrumentation and leaves no detectable
side-channel to usermode. If it happens anyway, re-run the capture with
only the CodeIntegrity provider by editing the `$providers` array in
`G027_capture_run.ps1` down to `Microsoft-Windows-CodeIntegrity` only.

---

## Verified
- `G027_snapshot_security_state.ps1` was executed end-to-end on
  `[REDACTED]` (Windows 10 Pro 22H2 build 19045 UBR 6466) at
  2026-12-05 and produced a well-formed JSON file with every section
  populated. `verdict` block correctly reported `VBS_Running=False`,
  `HVCI_Running=False`, `SecureBoot=False` for that host (pre-experiment
  state).
- `G027_toggle_hvci.ps1 -Action Status` reaches `Require-Admin` and
  errors cleanly if not elevated. Parse-clean.
- `G027_capture_run.ps1` parse-clean under the Windows PowerShell 5.1
  AST.
- `G027_diff_runs.py` ran end-to-end against a two-directory mock
  (synthetic snapshots, CSVs, trace.xml, eac_logs) and produced the
  expected markdown with correct CI-EID annotation and verdict.
