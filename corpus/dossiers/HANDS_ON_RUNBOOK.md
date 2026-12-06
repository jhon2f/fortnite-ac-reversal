# HANDS_ON_RUNBOOK — 15 dynamic-capture kits Potato can't fire on its own

> Sole operator doc for the kits under `C:\Users\user\Downloads\eac\dynamic_capture\`.
> Each kit's full README is the source of truth for internals; this runbook is the
> firing order, pre-flight checklist, copy-paste command, and revert steps.
>
> Generated: 2026-12-05. Byte state at generation time:
> `verify_harness.py --no-run` → PASS=15 FAIL=0 (all 7 pinned binary SHA256s match).
> Live `eac_usermode_*.dll` latest rotation
> (`eac_usermode_485212454814.dll`, 2026-12-05 04:17:44 UTC, 21 432 bytes)
> SHA256 `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`
> == pinned `binaries\eac_usermode_stub.dll` SHA256 (bitwise identical).
> `EasyAntiCheat_EOS` service state: `Stopped` / StartType `Manual`.
>
> **Hard rule:** everything in this runbook is live-state capture. Nothing here
> modifies the driver (`EasyAntiCheat_EOS.sys`) or the service EXE. META7 is the
> only kit that mutates on-disk state (the rotating user-mode stub), and it
> restores in a `finally` block on every exit path.

---

## 0. MASTER PRE-FLIGHT CHECKLIST — run ONCE per session

Run these six steps in one elevated PowerShell before firing any kit. Every
kit assumes they're already green.

```powershell
# 0.1 Open an elevated PowerShell as the user `user` (must be in
#     BUILTIN\Administrators). Right-click PowerShell -> Run as administrator.
whoami /groups | Select-String "S-1-5-32-544"   # expect: Mandatory group

# 0.2 Confirm the EAC install surface is where the kits expect it.
Test-Path 'C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys'
Test-Path 'C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe'
Test-Path 'C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\'
Test-Path 'C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\'
# All four must be True.

# 0.3 Scratchpad clean (per-session; safe to wipe between runs).
$sp = "$env:LOCALAPPDATA\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad"
New-Item -ItemType Directory -Force -Path $sp | Out-Null
Get-ChildItem $sp -Force | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue

# 0.4 Byte-pin check: binaries under extract/ match the dossier claims.
Set-Location C:\Users\user\Downloads\eac
py -3 extract\verify_harness.py --no-run
# Expect final line: "PASS=15 FAIL=0 STALE=0 INDET=8 ERR=0 rc=0"
# INDET=8 is script-claims skipped under --no-run — normal.

# 0.5 Live rotating-stub snapshot. Latest file by LastWriteTime, SHA256 == pin.
$live = Get-ChildItem C:\Windows\System32\eac_usermode_*.dll |
        Sort-Object LastWriteTime -Descending | Select-Object -First 1
$live_h = (Get-FileHash -Algorithm SHA256 -LiteralPath $live.FullName).Hash
$pin_h  = (Get-FileHash -Algorithm SHA256 `
             -LiteralPath C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll).Hash
"live=$($live.Name) sha256=$live_h"
"pin =eac_usermode_stub.dll sha256=$pin_h"
if ($live_h -ne $pin_h) { Write-Warning "STUB DRIFT — pin is stale; refresh binaries/ before META7." }

# 0.6 OPSEC redactor path (per OPSEC_AUDIT.md §redactor, line 371).
#     Materialize the redactor from OPSEC_AUDIT.md before publishing any
#     artifact outside this machine. Target path (kits reference it by name):
'C:\Users\user\Downloads\eac\opsec_redact.py'
# Not present yet on disk — copy the script block from OPSEC_AUDIT.md the
# first time you need to redact a capture before sharing.
```

If any step fails, stop and fix before continuing. Firing kits against a
drifted pin or an untracked scratchpad corrupts the audit chain.

---

## 1. ROI shortlist — fire these three first

If you only have an afternoon, do these in order. They retire the three
largest open capture gaps for the least operator effort:

1. **G028 — DACL on `\Device\EasyAntiCheat_EOS`.** 2-5 min, read-only, no
   Fortnite running required. Byte-verifies the one SDDL fact that static
   reverse of the VMProtect'd `.rdata` could not surface. Free win.
2. **G017 — EOSSDK IAT hook (Frida on Fortnite).** 10-20 min once Fortnite
   is in the lobby. Produces the only byte-ground-truth record of which
   `EOS_AntiCheat*` exports Fortnite actually calls and in what order —
   closes the *Fortnite side* of the IPC contract that the static reverse
   of `EasyAntiCheat_EOS.dll` alone cannot. **Ban-risk: HIGH if run during
   a match; MEDIUM in the lobby. Lobby-only.**
3. **G005 — kd on the 13 opaque IOCTL handlers.** 20-30 min of normal
   gameplay on a dedicated target+host pair. Converts 13 of 15 VM-dispatched
   handlers from "shape unknown" to "byte-verified Type3InputBuffer /
   UserBuffer semantics." No other kit fills this gap. Requires a second
   Windows machine as kd host; **ban-risk: HIGH** (net kernel debug is a
   detected attach surface — run on a throwaway account).

Everything else is back-fill against those three.

---

## 2. GROUPING — 15 kits by ban-risk + setup-cost

| Group | Kits | When to fire |
|---|---|---|
| **A. Free wins** (no game launch) | G028 | Any time, 2-5 min each. |
| **B. Safe low-cost** (Fortnite running, outside a match) | G017, G020, G021, G024, META2 | After 0.x complete, Fortnite in lobby. |
| **C. Safe medium-cost** (requires reboot / kd host) | G005, G027 | Dedicated session. 30-45 min each + reboot(s). |
| **D. State-mutating but reversible** | G023, META7 | After backing up. Confirm revert path first. |
| **E. Pure static research** (CDN / corpus; no live game) | G002, G006, META3 | Any time. Offline-safe. |
| **F. Network capture** | G026, META9 | During launch / lobby. Passive. |

> Note: META2 was absent from the audit's grouping index; placed in Group B
> [inferred] because it is a dynamic game-process memory read (ctypes
> `NtReadVirtualMemory`) that assumes Fortnite is running and belongs with
> G017 by operator shape.
>
> Note: G002 is nominally "live-dump"; it's in Group E because the
> deliverable (byte-for-byte diff of on-disk adll vs in-memory image) is a
> one-shot snapshot that behaves like a static research step — no sustained
> live-session dependency beyond the 30-second procdump window.

---

# 3. KIT PAGES

Each page below:

- `gap_id`, title
- Pre-flight checklist (3-5 bullets specific to this kit; master
  checklist §0 is assumed green)
- Copy-paste command (one block, elevated PS unless noted)
- Expected runtime
- Success signal
- Failure modes + recovery
- Post-flight (what gets written where)
- Revert steps (if any state mutated)
- Ban-risk: `none` / `low` / `medium` / `high`
- Link to full README

---

## GROUP A — Free wins

### G028 — DACL on `\Device\EasyAntiCheat_EOS`

- **gap_id:** G028
- **Title:** Dump the live SDDL of the EAC device object.
- **Pre-flight:**
  - Elevated PS (SeSecurityPrivilege required for `NtQuerySecurityObject`
    with full `SACL_SECURITY_INFORMATION`).
  - Fortnite does **not** need to be running — the service start alone loads
    the driver; `sc start EasyAntiCheat_EOSSys` is enough.
  - Python 3.9+ on `PATH` (`python --version`).
  - `pywin32` optional — the kit falls back to a pure-ctypes dumper.
- **Run (copy-paste):**
  ```powershell
  cd C:\Users\user\Downloads\eac\dynamic_capture
  .\G028_wait_and_capture.ps1 -TimeoutSec 600 -PollMs 1000
  ```
- **Runtime:** 2-5 min (10 min hard cap waiting for driver RUNNING).
- **Success signal:** `[G028] DACL dumped to G028_dacl_<ts>.json` and
  `G028_dacl_<ts>.sddl` with a non-empty `D:` ACE list. First ACE should
  include `(A;;GA;;;SY)` (LocalSystem GENERIC_ALL) — matches
  `EAC_MASTER_DOSSIER.md §15.1` inference.
- **Failure modes:**
  - *Driver never reaches RUNNING.* → `sc start EasyAntiCheat_EOSSys` in a
    separate elevated shell, re-run with `-NoWait`.
  - *`CreateFile(\\.\EasyAntiCheat_EOS)` returns ACCESS_DENIED.* → expected
    if the DACL grants no Everyone bits; use the `NtOpenSymbolicLink` path
    in `G028_dump_dacl.py --via-objmgr`.
- **Post-flight:**
  - `dynamic_capture/G028_dacl_<ts>.json` — parsed SDDL + per-ACE breakdown.
  - `dynamic_capture/G028_dacl_<ts>.sddl` — raw SDDL string.
  - `dynamic_capture/G028_session_<ts>.log` — full `Start-Transcript`.
- **Revert:** none. Read-only `NtQuerySecurityObject`.
- **Ban-risk:** **none** — a stock `NtQuerySecurityObject` call issued by
  any process with `READ_CONTROL` on the device. Indistinguishable from
  `Sysinternals ObjectExplorer` or `winobj`.
- **README:** `dynamic_capture\G028_README.md`

---

## GROUP B — Safe low-cost (Fortnite running, outside a match)

### G017 — EOSSDK IAT hook (Frida on Fortnite)

- **gap_id:** G017
- **Title:** Catalog the Fortnite ↔ EAC API contract from the live side.
- **Pre-flight:**
  - Elevated PS.
  - Python 3.9+ + `pip install frida frida-tools` (the `.ps1` auto-installs
    on first run; prefer a dedicated venv under `scratchpad\venv_g017\`).
  - Fortnite must be at the Epic lobby or EOS splash — **not** in an active
    match. Frida attach on `FortniteClient-Win64-Shipping_EAC_EOS.exe`
    during a match is a reliable detection.
  - Secondary, throwaway Epic account signed in — Frida attach is a hard
    trip signal regardless of what it reads.
- **Run (copy-paste):**
  ```powershell
  cd C:\Users\user\Downloads\eac\dynamic_capture
  powershell -ExecutionPolicy Bypass -File .\G017_capture.ps1
  # waits up to 5 min for Fortnite, injects, streams .jsonl
  # Ctrl+C in the controller to unload hooks cleanly (bytes restored).
  ```
- **Runtime:** 10-20 min (5 min attach wait + 5-15 min capture window in
  lobby; stop before matchmaking resolves).
- **Success signal:** console prints `[G017] hooks live: N` (typically
  40-60 for the current EOSSDK rev) and a stream of
  `first-call: EOS_AntiCheat_Client_RegisterPeer ...` lines.
- **Failure modes:**
  - *`frida.ProcessNotFoundError`.* → Fortnite is between splash and lobby;
    increase `-WaitSeconds` or wait for the lobby, then re-run.
  - *`frida.TransportError: process crashed`.* → EAC noticed the attach.
    Restart Fortnite, consider a different kit — G017 against this build
    needs a cleaner timing window; see `G017_README.md §Troubleshooting`.
  - *Zero hits in 2 min.* → Fortnite unpacked a different EOSSDK revision
    than the pin; re-run `verify_harness.py` on `binaries\EOSSDK-*`.
- **Post-flight:**
  - `dynamic_capture\captures\G017_<ts>.jsonl` — one record per call, args
    + first-call backtrace.
  - `dynamic_capture\captures\G017_<ts>.summary.json` — unique call sites,
    call counts, argument-shape histograms.
- **Revert:** Ctrl+C unloads the agent; Frida restores every hooked byte.
  No persistent state. Terminate Fortnite normally (do NOT kill the
  process — a crash exit is itself a ban signal).
- **Ban-risk:** **HIGH** during a match (any Frida injection on an
  EAC-protected image is a documented trip). **MEDIUM** in the lobby.
  Treat this kit as single-use on a burner account.
- **README:** `dynamic_capture\G017_README.md`

### G020 — ETW stub-load capture + resolver hook

- **gap_id:** G020
- **Title:** Where does `eac_usermode_*.dll` land, and which RIP ranges
  does its resolver trust?
- **Pre-flight:**
  - Elevated PS (`logman -ets` on `Microsoft-Windows-Kernel-Process`
    requires `SeSecurityPrivilege`).
  - EAC must have run on this machine at least once (`eac_usermode_*.dll`
    present — covered by §0.5).
  - Dry-run with the rundll32 harness before the real session — proves
    the pipeline against your own token with no PPL on the way.
  - Python + `frida` (same as G017) if you plan to run the real Fortnite
    resolver hook; the ETW half alone is Python-free.
- **Run — dry-run (no game):**
  ```powershell
  cd C:\Users\user\Downloads\eac\dynamic_capture
  .\G020_capture_image_load_etw.ps1 -Action Start
  # in a second elevated shell:
  python .\G020_hook_resolver_frida.py --test-harness --duration 15
  # back in first shell:
  .\G020_capture_image_load_etw.ps1 -Action Stop
  python .\G020_parse_resolver_hits.py .\captures\eac_resolver_hits_*.jsonl
  ```
- **Run — real session (Fortnite in lobby):**
  ```powershell
  .\G020_run_all.bat
  ```
- **Runtime:** dry-run ~30 s. Real session 10-20 min of lobby time.
- **Success signal:** `captures\eac_resolver_hits_<ts>.caller_hist.csv`
  non-empty; `api_status.csv` shows a mix of `STATUS_SUCCESS` and
  `STATUS_ACCESS_DENIED` keyed by caller RIP range.
- **Failure modes:**
  - *tracerpt XML-grep yields zero image-load events.* → session wasn't
    started elevated; re-check `whoami /groups`.
  - *Frida injection into real Fortnite crashes the game.* → fall back to
    the ETW-only half; it still answers the "how does the stub land"
    sub-question without touching the game process.
- **Post-flight:**
  - `captures\stub_image_load_<ts>.{etl,xml,csv}` — raw + decoded ETW.
  - `captures\eac_resolver_hits_<ts>.jsonl` — per-call resolver events
    (dry-run only unless you ran the real-session half).
  - `captures\*.caller_hist.csv`, `*.api_status.csv`,
    `*.api_by_caller.csv` — reduced.
- **Revert:** `logman stop EAC_StubLoad -ets` is idempotent. Dry-run
  rundll32 lifetime < 2 s, no persistent processes. No kernel driver
  installed, no registry writes.
- **Ban-risk:** **low** for the ETW-only half. **HIGH** if you run the
  Frida real-session hook against Fortnite (same reason as G017).
- **README:** `dynamic_capture\G020_README.md`

### G021 — ETW stub-rotation cadence

- **gap_id:** G021
- **Title:** Measure rotation rate + creator/deleter PIDs of
  `eac_usermode_*.dll`.
- **Pre-flight:**
  - Elevated PS.
  - At least one prior EAC run — the baseline `pre_snap` needs populated
    `C:\Windows\System32\eac_usermode_*.dll` set (confirmed in §0.5).
  - Plan a 15-60 min Fortnite session for the measurement window.
  - 512 MB free disk under `dynamic_capture\captures\` (ETL ring buffer
    cap).
- **Run:**
  ```cmd
  cd C:\Users\user\Downloads\eac\dynamic_capture
  G021_run.bat start
  :: ---- launch Fortnite, play / idle for 15-60 minutes ----
  G021_run.bat stop
  ```
- **Runtime:** 15-60 min of session time + ~30 s decode.
- **Success signal:** `stub_rotation_<ts>.json` contains non-zero
  `events.create` and `events.delete` counts, and `cadence.create.mean_s`
  is finite (not null).
- **Failure modes:**
  - *Zero rotations observed.* → Fortnite did not demand-start the service
    (match never resolved). Play one actual match; the ETW session can
    stay running across matches.
  - *`tracerpt` fails with E_OUTOFMEMORY on very long sessions.* → cap the
    session at 2 h; the 512 MB ring will have overwritten anyway.
- **Post-flight:**
  - `captures\stub_rotation_<ts>.{etl,xml,json,txt}` — raw + cadence stats.
  - `captures\stub_pre_snap_<ts>.json`, `stub_post_snap_<ts>.json` — hash
    snapshots.
  - `captures\eac_process_map_<ts>.csv` — PID → image path.
- **Revert:** `logman stop EAC_StubRotation -ets` is idempotent; the
  cleanup block in the PS1 fires on error or Ctrl+C.
- **Ban-risk:** **low** — pure kernel-provider ETW, no attach, no memory
  reads. EAC rotates the stubs itself, so observing the rotation is
  passive.
- **README:** `dynamic_capture\G021_README.md`

### G024 — ProcMon heartbeat / scan-interval capture

- **gap_id:** G024
- **Title:** Measure EAC's internal scan cadence (per-pattern inter-event
  deltas).
- **Pre-flight:**
  - Elevated PS.
  - Fortnite running during the capture window (lobby + 1-2 matches is
    ideal; AFK in a match is the cleanest cadence read).
  - Procmon's kernel filter driver (`PROCMON24`) will load — this is a
    Microsoft-signed driver, but EAC *does* notice unusual mini-filters.
    Expect a possible heuristic flag; benign on burner account.
  - `python -c "import procmon_parser"` must succeed if you intend to
    regenerate the `.pmc` from source (`G024_build_pmc.py`). The checked-in
    `G024_eac_filters.pmc` works as-is without this dependency.
- **Run (standard 30 min capture):**
  ```powershell
  cd C:\Users\user\Downloads\eac\dynamic_capture
  .\G024_capture_procmon.ps1
  ```
- **Run (5 min smoke test):**
  ```powershell
  .\G024_capture_procmon.ps1 -DurationSeconds 300
  ```
- **Runtime:** 5-30 min capture + 1-2 min analyzer.
- **Success signal:** `captures\<ts>\G024_result_patterns.csv` contains at
  least one row flagged `heartbeat` (cv ≤ 0.30, count ≥ 10, mean ≥ 10 ms)
  — typically the EAC service's registry-poll loop.
- **Failure modes:**
  - *Procmon driver refuses to load.* → HVCI blocking an older ProcMon.
    Download a current signed copy from Sysinternals and re-run.
  - *CSV export is empty.* → the `.pmc` filter dropped everything; re-run
    with `-NoFilter` and post-filter in Python.
- **Post-flight:**
  - `captures\<ts>\<ts>.pml` — native ProcMon log (binary).
  - `captures\<ts>\G024_eac.csv` — exported CSV.
  - `captures\<ts>\G024_result_{summary.json,patterns.csv,report.txt}` —
    analyzer output.
- **Revert:** ProcMon unloads its driver on clean exit. If a reboot
  happens mid-session, `fltmc unload PROCMON24` in an elevated shell.
- **Ban-risk:** **medium** — ProcMon's kernel mini-filter is a
  well-documented footprint; EAC's kernel driver does enumerate loaded
  filters (see `12_kernel_callbacks.md`). Not a *guaranteed* trip, but
  not stealth either.
- **README:** `dynamic_capture\G024_README.md`

### META2 — Fortnite game-side half of the EOSSDK ↔ EAC IPC

- **gap_id:** META2
- **Title:** Dump the unpacked Fortnite image after EOSSDK resolve, then
  capstone-xref the `EOS_AntiCheat_*` call sites. [inferred placement]
- **Pre-flight:**
  - Elevated PS (`PROCESS_VM_READ` on the protected game image).
  - Fortnite running and past EOS splash — the TLS callbacks must have
    completed unpack.
  - Python 3.9+ + `pip install pefile capstone`.
  - ≥ 3 GB free under `dynamic_capture\` (the unpacked image is large).
- **Run:**
  ```cmd
  cd C:\Users\user\Downloads\eac\dynamic_capture
  META2_capture.bat
  ```
  Or granular:
  ```powershell
  powershell -ExecutionPolicy Bypass -File META2_capture.ps1 -Wait 600
  python META2_dump.py --out .
  python META2_analyze.py --in .
  ```
- **Runtime:** 30-120 s for the dump + 3-6 min for the capstone sweep
  (single-threaded across the whole image).
- **Success signal:** `META2_analyze.py` prints ≥ 10 unique
  `EOS_AntiCheat_*` call sites with RVA + disassembly context.
- **Failure modes:**
  - *Zero imports found in the dumped image.* → unpack hadn't completed;
    wait for the Fortnite lobby and re-run with `-Wait 600`.
  - *`PROCESS_VM_READ` fails with ACCESS_DENIED.* → fall back to
    `-UseProcdump` (procdump is Microsoft-signed; less stealthy but works).
- **Post-flight:**
  - `META2_dump_<ts>.bin` — unpacked Fortnite image (≤ 500 MB).
  - `META2_analyze_<ts>.json` — call-site index.
- **Revert:** read-only against the live game — no mutation. No driver
  installed, no registry writes. Dumps stay on disk until you clean them.
- **Ban-risk:** **medium-high** — `NtReadVirtualMemory` against the
  protected Fortnite process, especially large sequential reads of the
  full image, is a detection path. Lower than Frida but non-zero.
- **README:** `dynamic_capture\META2_README.md`

---

## GROUP C — Safe medium-cost (reboot / kd host required)

### G005 — kd on the 13 opaque IOCTL handlers

- **gap_id:** G005
- **Title:** Byte-verify Type3InputBuffer / UserBuffer semantics on the 13
  VM-dispatched IOCTL handlers of `EasyAntiCheat_EOS.sys`.
- **Pre-flight:**
  - Dedicated **host** machine with Windows SDK → `kd.exe` at
    `C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe`.
    Confirm `Get-AuthenticodeSignature` returns `Valid` / "Microsoft Windows".
  - **Target** = this machine (user). Net kernel debug requires a reboot
    after `bcdedit /debug on`. **Snapshot the Fortnite VM first** —
    net-debug flag itself is detectable.
  - Both host + target on same L2 segment; UDP port (default 50000) open
    both directions.
  - Throwaway Epic account on the target — kd attach during a live Fortnite
    session is a well-documented ban trip. Expect the account to burn.
  - Backup target BCD: the kit emits `G005_bcd_backup.bcd` on first run.
- **Run (target first, host second):**
  ```powershell
  # TARGET (this machine), one-shot:
  cd C:\Users\user\Downloads\eac\dynamic_capture
  .\G005_capture.bat setup-target
  # -> enables bcdedit /debug on + net transport, backs up BCD, prompts reboot.

  # After reboot on TARGET: launch Fortnite normally.

  # HOST (other machine), one-shot:
  .\G005_capture.bat capture
  # -> kd.exe attaches, loads G005_capture.wdbg, runs 15 min, detaches.

  # Back on TARGET when done:
  .\G005_capture.bat revert
  # -> restores BCD from G005_bcd_backup.bcd, requires one more reboot.
  ```
  Parse (host or target after artifact transfer):
  ```powershell
  python .\G005_parse_capture.py --log G005_capture.log --out G005_summary.json
  ```
- **Runtime:** 20-30 min total (2 min setup + reboot, 15 min capture, 1 min
  parser; 1 min revert + reboot).
- **Success signal:** `G005_summary.json` contains all 14 handler VAs with
  ≥ 10 hits each, and for the 13 previously-opaque ones, a non-empty
  `type3_input_buffer_sample` + `user_buffer_sample` field.
- **Failure modes:**
  - *kd never attaches.* → firewall on UDP 50000 both sides; the setup
    script prints the key — re-key the host if the target was reinstalled.
  - *Target hangs at kd break-in during a match.* → EAC session timed out
    server-side. Do not Ctrl+Break into kd during active gameplay; the
    capture script uses `-DurationMinutes` to stay out of this failure
    mode.
  - *Handler never hits.* → cold handler (e.g., `0x22E063`, `0x22E06B`);
    expected. The parser extracts partial shape even at 1-2 hits.
- **Post-flight:**
  - `G005_capture.log` — kd transcript.
  - `G005_summary.{json,md}` — per-handler byte-verified shape.
  - `G005_bcd_backup.bcd` — target BCD before net-debug enable (DO NOT
    DELETE until after `revert`).
  - `G005_debug_key.txt` — net-debug key (deletable after revert).
- **Revert:**
  ```powershell
  .\G005_capture.bat revert
  # restores BCD, prompts reboot, confirms bcdedit /debug off.
  ```
- **Ban-risk:** **HIGH** — net kernel debug is one of the most reliable
  anti-cheat trip signals. Treat the target account as single-use.
- **README:** `dynamic_capture\G005_README.md`

### G027 — HVCI / VBS / Secure Boot A/B

- **gap_id:** G027
- **Title:** Does EAC behave differently under HVCI on vs off? Does it
  require Secure Boot?
- **Pre-flight:**
  - Elevated PS. Admin can toggle HVCI via `DeviceGuard` reg path — the
    kit does this via `G027_toggle_hvci.ps1`.
  - **Two boots required** (one per HVCI state). Allocate ~90 min including
    reboot overhead.
  - Secure Boot is NOT scripted — it lives in UEFI firmware. If you want
    that leg too, plan a manual BIOS flip.
  - Disk: 4 GB free for ETL ring buffer + evtx exports.
- **Run (per state):**
  ```powershell
  cd C:\Users\user\Downloads\eac\dynamic_capture
  .\G027_toggle_hvci.ps1 -Action Status        # record starting state
  # (optional) .\G027_toggle_hvci.ps1 -Action Disable ; reboot
  .\G027_capture_run.ps1 -RunLabel HVCI_ON     # or HVCI_OFF
  # script prints "Capture live." — launch Fortnite, play one match,
  # exit game. Script auto-stops on game exit.

  # repeat on the other HVCI state, then diff:
  python .\G027_diff_runs.py `
      --a runs\<ts>_HVCI_ON `
      --b runs\<ts>_HVCI_OFF
  ```
- **Runtime:** 30-45 min per leg; 60-90 min for both.
- **Success signal:** both leg dirs populated with
  `security_state_{pre,post}.json`, `trace.etl`, `trace.xml`,
  `eac_modules.csv`, `evt_*.evtx` set. `diff_runs.py` prints a non-empty
  delta.
- **Failure modes:**
  - *ETL grows past 2 GB.* → ring buffer caps at `-EtlMaxMB 2048`; oldest
    events overwritten, not an error.
  - *HVCI toggle requires a reboot and nothing captured yet.* → that's by
    design; `toggle_hvci.ps1` only sets the policy; reboot is manual.
  - *Fortnite fails to launch under HVCI off.* → inform both legs of the
    diff; absence IS the signal.
- **Post-flight:**
  - `runs/<ts>_HVCI_<state>/` — full artifact dir per `README §What each
    capture produces`.
  - `diff/<ts>_HVCI_ON_vs_OFF.{json,md}` — reduced delta.
- **Revert:**
  ```powershell
  .\G027_toggle_hvci.ps1 -Action Restore
  # reads the initial state recorded on first run, flips back, reboot once.
  ```
- **Ban-risk:** **low** — HVCI toggle is a legitimate admin operation; ETW
  sessions are passive. The only non-passive step is launching Fortnite
  once per state, which is the whole point.
- **README:** `dynamic_capture\G027_README.md`

---

## GROUP D — State-mutating but reversible

### G023 — Detection-vector probe matrix

- **gap_id:** G023
- **Title:** Fire 5 benign surrogate probes against detection vectors
  and record what EAC telemetry flags.
- **Pre-flight:**
  - Elevated PS.
  - **Private or offline Epic account** — the `-IAmInPrivateOrOffline`
    switch is a required confirmation. Do not run while logged in to Sam's
    primary account.
  - Default run skips the P5 reboot-opt-in; use `-EnableDebugOptIn` only
    on a throwaway target you can afford to reboot.
  - Fortnite not required for P2-P5; P1 benefits from a hand-launched game
    during its wait window (`-P1WaitSeconds 120`).
- **Run (safe default):**
  ```cmd
  C:\Users\user\Downloads\eac\dynamic_capture\G023_run.bat -IAmInPrivateOrOffline
  ```
  Full matrix with P5 mutation (requires reboot):
  ```cmd
  G023_run.bat -IAmInPrivateOrOffline -EnableDebugOptIn
  ```
- **Runtime:** 45-90 s default; up to 3 min with `-P1WaitSeconds 120`.
  Reboot adds ~3 min if `-EnableDebugOptIn` is set.
- **Success signal:** `output\G023_<ts>\probe_matrix.json` contains 5
  entries (P1-P5) each with `before`/`after` snapshots and a `verdict`
  field (one of `no-op`, `flagged`, `error`).
- **Failure modes:**
  - *P1 sees zero EAC activity.* → Fortnite never launched during the wait;
    increase `-P1WaitSeconds` or launch by hand.
  - *P5 fails to toggle KD policy.* → `-EnableDebugOptIn` not set; this is
    intentional protection.
- **Post-flight:** `output\G023_<ts>\` with per-probe JSON, ETW XML, pre/post
  snapshots.
- **Revert:** each probe's `after` snapshot is designed to equal its
  `before` snapshot (kit calls "reversal"); for P5 only, reboot is required
  to clear KD-opt-in. The script prints the reversal verdict per probe at
  exit.
- **Ban-risk:** **low-medium** — P1-P4 are byte-benign reads. P5 flips a
  reboot-persistent Windows state and MAY be independently detected
  server-side by EAC's `SystemConfigSanctionCheck`. Private/offline flag
  reduces but doesn't eliminate that risk.
- **README:** `dynamic_capture\G023_README.md`

### META7 — Stub-replacement attack probe

- **gap_id:** META7
- **Title:** Prove whether the EAC service signature-verifies the live
  `eac_usermode_*.dll` before load.
- **Pre-flight:**
  - Elevated PS.
  - Fortnite must be **closed** at probe start. The kit picks the latest
    rotation, backs up its bytes + ACL + owner, patches one byte in the
    `.text` tail-INT3 pad (raw `0x1FFE`), and waits for the next Fortnite
    launch to classify the verdict.
  - Dry-run FIRST, always:
    ```powershell
    cd C:\Users\user\Downloads\eac\dynamic_capture
    powershell -NoProfile -ExecutionPolicy Bypass -File .\META7_run.ps1 -DryRun
    ```
    Confirms the patched copy's Authenticode flips to `HashMismatch`
    without touching the live file.
  - `backups\<ts>\` writable — this is the recovery path.
  - Burner Epic account. The verdict is a strong trip signal regardless of
    outcome.
- **Run (real probe):**
  ```powershell
  # elevated PowerShell, Fortnite closed
  cd C:\Users\user\Downloads\eac\dynamic_capture
  powershell -NoProfile -ExecutionPolicy Bypass -File .\META7_run.ps1 -WaitSeconds 180
  # launch Fortnite normally within the wait window.
  ```
- **Runtime:** 5 min (setup + wait + verdict + auto-revert). `-WaitSeconds`
  default 180.
- **Success signal:** prints one of `REJECTED`, `REPLACED_BY_EAC`,
  `ACCEPTED_NO_CHECK`, `MIXED/INCONCLUSIVE` with a byte-verified rationale.
  The `finally` block confirms original bytes restored.
- **Failure modes:**
  - *`takeown` fails.* → the live rotation changed between read and patch;
    the kit retries once, then aborts without mutation. Safe.
  - *Verdict is MIXED.* → re-run with longer `-WaitSeconds`; the launcher
    didn't finish its load cycle inside the window.
  - *Ctrl+C during the wait.* → `finally` block fires; original bytes
    restored from `backups\<ts>\`.
- **Post-flight:**
  - `backups\<ts>\<stub>.orig` — byte-for-byte backup of the live stub.
  - `backups\<ts>\acl.txt` — `icacls /save` snapshot.
  - `META7_verdict_<ts>.json` — verdict + artifact hashes.
- **Revert — automatic on every exit path:**
  ```powershell
  # manual emergency restore (if auto-revert failed):
  powershell -NoProfile -ExecutionPolicy Bypass -File .\META7_restore_from_backup.ps1 `
      -BackupDir "C:\Users\user\Downloads\eac\dynamic_capture\backups\<ts>"
  # re-writes original bytes, re-applies ACL via icacls /restore,
  # sets owner back to NT SERVICE\TrustedInstaller.
  ```
- **Ban-risk:** **HIGH** — modifies a live anti-cheat binary on disk, even
  briefly. Always burner account. Never run on Sam's primary account.
- **README:** `dynamic_capture\META7_README.md`

---

## GROUP E — Pure static research

### G002 — Fresh adll live-dump + diff

- **gap_id:** G002
- **Title:** Prove byte equivalence of on-disk `EasyAntiCheat.packed (1).dll`
  vs its runtime image, section-by-section.
- **Pre-flight:**
  - Elevated PS (procdump needs `SeDebugPrivilege`).
  - `tools\procdump64.exe` — auto-fetched from sysinternals; the kit
    Authenticode-verifies before running.
  - Fortnite running (lobby OK) — the adll must be mapped into the live
    process at probe time.
  - On-disk reference `EasyAntiCheat.packed (1).dll` exists at
    `C:\Users\user\Downloads\eac\` (confirmed by `verify_harness`).
- **Run:**
  ```powershell
  cd C:\Users\user\Downloads\eac\dynamic_capture
  .\G002_capture_adll_live.ps1
  ```
  Explicit args:
  ```powershell
  .\G002_capture_adll_live.ps1 `
    -ProcessNames 'FortniteClient-Win64-Shipping.exe' `
    -ModuleName 'EasyAntiCheat.packed.dll' `
    -OnDiskReference 'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll' `
    -TimeoutSec 1200
  ```
- **Runtime:** ~1 min end-to-end once the target process is up; procdump
  snapshot + carve + diff all fit in a single admin session.
- **Success signal:** `adll_live_<ts>.diff.txt` emitted; per-section diff
  count matches the known-good baseline of ~25,727 differing bytes
  grouped `.data=12863`, `.rdata=12550`, `header_or_gap=314` (ImageBase
  ASLR patch at RVA 0xaa + inter-section 0xCC padding + runtime IAT fill).
- **Failure modes:**
  - *procdump refuses to snap PPL.* → the kit uses `PssCaptureSnapshot`
    not an attach; if the fallback path fires, inspect
    `procdump_<ts>.stderr.log`.
  - *No module found.* → `-ModuleName` mismatch (EAC sometimes ships the
    module under a different basename inside Fortnite's copy — compare
    with `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\
    Win64\EasyAntiCheat\`).
- **Post-flight:**
  - `adll_live_<ts>.dmp` — 1-4 GB full-memory minidump.
  - `adll_live_<ts>.image.bin` — flat `SizeOfImage` carve (0x22fd000 B).
  - `adll_live_<ts>.image.bin.mask` — mapped-page mask.
  - `adll_live_<ts>.manifest.json` — hashes + coverage + sections.
  - `adll_live_<ts>.diff.txt` — human diff report.
- **Revert:** none. `PssCaptureSnapshot` does not pause the process beyond
  snapshot time (< 100 ms). procdump is Microsoft-signed.
- **Ban-risk:** **medium** — procdump-style snapshot on Fortnite is
  detectable (ETW process-snapshot events). Low profile but not none.
- **README:** `dynamic_capture\G002_README.md`

### G006 — ETW capture for IOCTL `0x22E047` PE-walker

- **gap_id:** G006
- **Title:** Which PE module does the byte-confirmed section-header
  walker at `EasyAntiCheat_EOS+0xCC729` parse?
- **Pre-flight:**
  - Elevated PS (ETW kernel providers).
  - Fortnite must be launched *during* the capture window — the IOCTL
    `0x22E047` is cold until first scan.
  - `logman` available (Windows built-in).
  - ~500 MB disk for two ETL ring buffers.
- **Run:**
  ```powershell
  cd C:\Users\user\Downloads\eac\dynamic_capture
  .\G006_capture_etw.ps1
  # script prompts: "Launch the game NOW"; launch Fortnite.
  # waits 3 min, post-processes automatically.
  ```
  Options:
  ```powershell
  .\G006_capture_etw.ps1 -DurationSeconds 300
  .\G006_capture_etw.ps1 -SkipPostProcess
  python .\G006_postprocess.py --capture-dir .\captures\run_<ts>\
  ```
- **Runtime:** ~4 min total, most of it the mandatory session window.
- **Success signal:** `captures\run_<ts>\g006_ioctl_hits.json` reports at
  least one call to IOCTL `0x22E047` with its input-buffer PE module path
  resolved.
- **Failure modes:**
  - *Zero IOCTL hits.* → EAC's scanner didn't fire during the 3 min
    window; extend to `-DurationSeconds 600` and play one match.
  - *tracerpt decode truncation.* → ring buffer wrap; re-run with a
    larger `-EtlMaxMB`.
- **Post-flight:**
  - `captures\run_<ts>\*.etl`, `*.xml` — raw + decoded.
  - `captures\run_<ts>\g006_ioctl_hits.json` — reduced.
  - `captures\run_<ts>\g006_report.md` — human summary.
- **Revert:** `logman stop EAC_IOCTL_0x22E047 -ets` idempotent. Cleanup in
  PS1 fires on error or Ctrl+C.
- **Ban-risk:** **low** — kernel-provider ETW only. No attach. One manual
  Fortnite launch (normal operation).
- **README:** `dynamic_capture\G006_README.md`

### META3 — EAC version-history timeline

- **gap_id:** META3
- **Title:** Build a SHA256-addressed corpus of every historical EAC
  binary reachable without a paid external service, then diff across
  builds.
- **Pre-flight:**
  - PS (admin NOT required — this reads `C:\Program Files` and
    `%AppData%\EasyAntiCheat`, no live process).
  - Python 3.9+ + `pip install pefile`.
  - Optional: VirusTotal API key (`$env:VT_API_KEY`) for the historical
    enrichment pass. Without it, the kit is still fully usable from local
    corpus + Winbindex.
  - ≥ 2 GB disk under `dynamic_capture\collected\`.
- **Run:**
  ```powershell
  cd C:\Users\user\Downloads\eac\dynamic_capture
  .\META3_run.ps1
  ```
  Or manual:
  ```powershell
  python .\META3_collect_history.py          # collect corpus
  python .\META3_build_diff_matrix.py        # diff
  ```
  Skip flags (useful while iterating):
  ```powershell
  python .\META3_collect_history.py --skip-local --skip-winbindex
  ```
- **Runtime:** cold collector 1-5 min (disk-scan dominated), diff builder
  10-60 s per 100 MB of corpus.
- **Success signal:** `diff\diff_matrix.csv` populated with one row per
  unique binary + at least one `diff\<family>\fileversion_diff.md`
  rendered per family (driver, bdll, adll, svc_exe, setup_exe, eossdk,
  stub, legacy, payload).
- **Failure modes:**
  - *Zero historical builds found.* → Winbindex path blocked; re-run with
    `--skip-winbindex` and rely on local-only corpus.
  - *`pefile.PE(fast_load=False)` OOM on the 500 MB Fortnite blob.* →
    don't include Fortnite itself; the kit filters by basename.
- **Post-flight:**
  - `collected\<sha256>\<basename>` — corpus.
  - `diff\diff_matrix.csv` — one row per binary.
  - `diff\<family>\fileversion_diff.md` — per-family churn.
- **Revert:** none. Pure disk corpus.
- **Ban-risk:** **none** — offline-only static research. Fortnite does not
  need to be running at any point.
- **README:** `dynamic_capture\META3_README.md`

---

## GROUP F — Network capture

### G026 — TLS-decrypt the cloud detection-rules feed

- **gap_id:** G026
- **Title:** Capture + decrypt TLS between EAC/Epic processes and the
  cloud rules feed.
- **Pre-flight:**
  - Elevated PS (pktmon kernel + ETW).
  - Wireshark v4.6.10+ at `C:\Program Files\Wireshark\tshark.exe`
    (confirmed by README `## What this captures`).
  - Path A (`SSLKEYLOGFILE`) is the first attempt — works if the target
    speaks OpenSSL / BoringSSL / Chromium-CEF (Epic launcher + modern
    installers do).
  - Path B / C are escalations — Schannel targets and cert-pinned
    targets. Don't start with those.
  - Fortnite does NOT need to be in a match — the rules fetch happens
    during launcher boot and periodically (2-5 min) during a lobby
    session.
- **Run (Path A, launcher):**
  ```powershell
  cd C:\Users\user\Downloads\eac\dynamic_capture
  .\G026_capture_tls.ps1 -Target launcher
  ```
  Or capture the Fortnite EAC-protected binary directly:
  ```powershell
  .\G026_capture_tls.ps1 -Target fortnite_boot
  ```
  Press `ENTER` in the capture window to stop. Post-process:
  ```powershell
  python .\G026_decrypt_and_extract.py --session "<session_dir>"
  ```
- **Runtime:** 5-15 min (launcher boot + lobby soak + decode).
- **Success signal:** `artifacts\detection_rules_candidates.json` contains
  at least one HTTP body whose JSON shape includes `rule / detection /
  signature / pattern / sha256 / hwid / offset / ban / yara / scanner`.
- **Failure modes:**
  - *tshark can't decrypt.* → `SSLKEYLOGFILE` empty; the target uses
    Schannel. Escalate to Path B (`netsh wininet`) or Path C (mitmproxy
    with cert pinning defeated out-of-band).
  - *pktmon captures nothing.* → session wasn't started elevated.
- **Post-flight:**
  - `captures\G026_<ts>\capture.{etl,pcapng}` — raw.
  - `captures\G026_<ts>\artifacts\tls_plaintext.txt` — decrypted protocol
    tree.
  - `captures\G026_<ts>\artifacts\sni_hosts.txt` — SNI inventory.
  - `captures\G026_<ts>\artifacts\http_objects\` — extracted bodies.
  - `captures\G026_<ts>\artifacts\detection_rules_candidates.json` —
    filtered triage.
- **Revert:** `pktmon stop` idempotent. Path C only: the mitmproxy script
  transparently reverts proxy env vars + cert-store on exit.
- **Ban-risk:** **low** — passive network capture. SSLKEYLOGFILE is set
  in the child process env only; no injection into EAC's processes.
- **README:** `dynamic_capture\G026_README.md`

### META9 — Active server-policy probe

- **gap_id:** META9
- **Title:** Capture the server-pushed policy blob from
  `modules-cdn.eac-prod.on.epicgames.com` during launcher boot.
- **Pre-flight:**
  - Elevated PS.
  - **Fortnite must NOT be running at start.** The kit anchors on the
    launcher's first `module_loaded` event.
  - Python 3.9+. `pktmon`, `tshark` (as G026).
  - Deployment id `62a9473a2dca46b29ccf17577fcf42d7` already resolved on
    this machine (confirmed by §0.2).
- **Run (one-click):**
  ```cmd
  cd C:\Users\user\Downloads\eac\dynamic_capture
  META9_run.bat
  :: click PLAY on Fortnite from Epic Games Launcher.
  :: capture auto-stops ~15 s after "successfully loaded in-game".
  ```
  Then extract:
  ```powershell
  python C:\Users\user\Downloads\eac\dynamic_capture\META9_extract_policy_blob.py `
      --session "C:\Users\user\Downloads\eac\dynamic_capture\captures\<session_id>_META9"
  ```
  Manual control:
  ```powershell
  powershell -NoProfile -ExecutionPolicy Bypass -File ^
      "C:\Users\user\Downloads\eac\dynamic_capture\META9_capture_policy_probe.ps1" ^
      -DeploymentId 62a9473a2dca46b29ccf17577fcf42d7 ^
      -DurationSeconds 120 ^
      -NoAutoStop
  ```
- **Runtime:** 2-5 min (launcher boot + auto-stop anchor + extractor).
- **Success signal:** `artifacts\META9_policy_report.md` + `META9_summary.
  json` present; `summary.policy_blob_sha256` non-null and
  `summary.cdn_host` equals `modules-cdn.eac-prod.on.epicgames.com`.
- **Failure modes:**
  - *Anchor never fires.* → launcher auth flow stalled; use `-NoAutoStop`
    and ENTER manually.
  - *Policy blob not seen.* → launcher already had a cached copy; delete
    `%APPDATA%\EasyAntiCheat\prod-fn\<deployment>\*.metadata` and re-run.
  - *Captures nothing.* → not elevated OR SSLKEYLOGFILE not inherited —
    use `-SkipNetsh` to isolate pktmon leg.
- **Post-flight:**
  - `captures\<session_id>_META9\capture.{etl,pcapng}` — raw.
  - `captures\<session_id>_META9\artifacts\META9_policy_report.md` —
    human report.
  - `captures\<session_id>_META9\artifacts\META9_summary.json` — SHA256
    of the policy blob + CDN host + field mapping.
- **Revert:** pktmon + netsh captures are idempotent. No env mutation
  outside the spawned launcher child.
- **Ban-risk:** **low** — same shape as G026, narrower target.
- **README:** `dynamic_capture\META9_README.md`

---

## 4. OPSEC footer — ALWAYS before sharing

Every capture folder under `dynamic_capture\captures\` contains at least
one `C:\Users\user\...` path literal, often the user email
(see `OPSEC_AUDIT.md` §P1 banned-strings list) inside launcher-log
artifacts, and sometimes Fortnite accountId / exchange-code residues.
Redact every artifact before any outward share:

```powershell
# materialize the redactor from OPSEC_AUDIT.md §redactor (line 371+)
#   target path: C:\Users\user\Downloads\eac\opsec_redact.py
# then over any capture bundle:
python C:\Users\user\Downloads\eac\opsec_redact.py `
    --in  C:\Users\user\Downloads\eac\dynamic_capture\captures\<session_id> `
    --out C:\Users\user\Downloads\eac\dynamic_capture\captures\<session_id>_redacted
```

**Hard rule:** the P1 banned strings in `OPSEC_AUDIT.md` (email, HWID
GUIDs, Epic AccountId, API keys) never leave this machine inside an
unredacted artifact. The redactor must be run on copies, never in place,
per `OPSEC_AUDIT.md §0` severity rubric.

---

## 5. Appendix — grouping index

| Group | Kit | Ban-risk | Runtime | Reboot? | Fortnite needed? |
|---|---|---|---|---|---|
| A | G028 | none | 2-5 min | no | no |
| B | G017 | HIGH (match) / MED (lobby) | 10-20 min | no | yes, lobby |
| B | G020 | low (ETW) / HIGH (Frida real) | 10-20 min | no | yes, lobby (real) |
| B | G021 | low | 15-60 min | no | yes, any state |
| B | G024 | medium | 5-30 min | no | yes, lobby+match |
| B | META2 | medium-high | 5-10 min | no | yes, post-splash |
| C | G005 | HIGH | 20-30 min | yes (target x2) | yes, any state |
| C | G027 | low | 60-90 min (both legs) | yes (per leg) | yes, one match per leg |
| D | G023 | low-medium | 1-3 min | optional (P5) | optional |
| D | META7 | HIGH | 5 min | no | will be launched during window |
| E | G002 | medium | ~1 min | no | yes, lobby |
| E | G006 | low | ~4 min | no | yes, launch during window |
| E | META3 | none | 1-5 min | no | no |
| F | G026 | low | 5-15 min | no | optional |
| F | META9 | low | 2-5 min | no | yes, cold launch |

End of HANDS_ON_RUNBOOK.
