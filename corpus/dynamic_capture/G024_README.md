# G024 — ProcMon heartbeat / scan-interval capture

**Gap:** G024 — measure EAC's internal scan cadence (how often the service
polls, how often file/registry ops fire, how often the kernel driver surfaces
through user-mode callers).

**Scope:** `EasyAntiCheat_EOS.sys` events, `FortniteClient*` / `EOSSDK`
process+thread events, EAC service file + registry accesses.

**Shape:** 30 min (configurable) of filtered ProcMon capture, then Python
post-processing of the CSV export to extract per-pattern inter-event deltas
and flag heartbeats vs. bursts.

---

## Files

| File | Role |
|---|---|
| `G024_build_pmc.py` | Generates `G024_eac_filters.pmc` using `procmon-parser`. Run once; outputs 1.6 KB binary filter config. |
| `G024_eac_filters.pmc` | ProcMon `/LoadConfig` input. 26 rules (see spec). Regenerable. |
| `G024_filter_spec.txt` | Plain-English description of the filter rules. The analyzer re-applies the same semantics in Python. |
| `G024_capture_procmon.ps1` | Main entrypoint. Admin-elevated PowerShell. Discovers (or downloads) `Procmon64.exe`, launches with filter + `/Runtime`, exports to CSV, invokes analyzer. |
| `G024_analyze_timing.py` | Post-processor. Reads CSV (stdlib-only), buckets rotating path fragments, computes per-pattern delta stats, flags heartbeats (cv ≤ 0.30, count ≥ 10, mean ≥ 10 ms) and bursts (cv ≥ 1.5). |
| `captures/<ts>/` | Output root per run (created on invocation). Contains `.pml`, `.csv`, `G024_manifest.json`, `G024_result_summary.json`, `G024_result_patterns.csv`, `G024_result_report.txt`. |

---

## Prerequisites

| Requirement | Why | How to satisfy |
|---|---|---|
| Elevated PowerShell (Administrator) | ProcMon loads a kernel driver (`PROCMON24.SYS`). Won't run from a non-admin shell. | Right-click PowerShell → *Run as administrator*. |
| Python 3.8+ on `PATH` | Analyzer + PMC builder. | `python --version` must print 3.8+. |
| `procmon-parser` Python package | PMC binary serialization. | `python -m pip install procmon-parser` (already installed in Sam's env per probe, version 0.4.0). |
| `Procmon64.exe` reachable | The capture tool. | Script auto-discovers winget / `C:\Program Files\Sysinternals` / `C:\Tools` installs. If none found it downloads `ProcessMonitor.zip` from `https://download.sysinternals.com`, verifies a valid Microsoft Authenticode signature on the extracted binary, and uses that. No `sha256` pin because Sysinternals rev their zip frequently; the signature check is the drift-proof trust path. |
| Fortnite / EAC running during capture | The whole point. | Launch Fortnite before or during the `/Runtime` window. For a cleaner cadence read, drop into a match and AFK. |

---

## Usage

Standard run (30 min, filter enabled, auto-analyze):

```powershell
cd C:\Users\user\Downloads\eac\dynamic_capture
.\G024_capture_procmon.ps1
```

Shorter run (5 min, e.g. to validate the pipeline before a real capture):

```powershell
.\G024_capture_procmon.ps1 -DurationSeconds 300
```

Capture everything (no `.pmc`), filter in post only — useful if the `.pmc`
filter is too aggressive and you want to see what you missed:

```powershell
.\G024_capture_procmon.ps1 -NoFilter -DurationSeconds 1800
```

Capture only, don't analyze yet:

```powershell
.\G024_capture_procmon.ps1 -SkipAnalyze
```

Analyze an existing CSV (re-run the analyzer standalone):

```powershell
python .\G024_analyze_timing.py --csv captures\20261205_143000\G024_eac.csv `
                                --out  captures\20261205_143000
```

Help:

```powershell
.\G024_capture_procmon.ps1 -Help
```

---

## Timing

| Phase | Wall time |
|---|---|
| Procmon discovery + filter build | < 1 s (hundreds of ms once procmon-parser is cached). |
| **Capture window** | `-DurationSeconds` seconds. Default **1800 s (30 min)**. |
| `/SaveAs` CSV export | ~1 min per 100 MB of `.pml` on a NVMe-class disk. A filtered 30-min idle-lobby capture is typically 50–300 MB → 1–5 min. |
| Analyzer | Stdlib Python, streaming CSV. ~10–30 s per 100 k rows. |

**Total wall-clock for the default run: ~35 min.** The capture is the long
pole; everything after `/Runtime` elapses is a couple of minutes.

---

## What "phase" to run in

The filter and analyzer don't care about game phase, but what you'll SEE
depends on when you capture:

| Phase | What dominates the top-N heartbeats |
|---|---|
| **Pre-launch (service running, game not)** | `EasyAntiCheat_EOS.exe` periodic registry polls + libcurl keep-alive to Epic cloud. |
| **Launcher → bootstrap** | Bursty creates of `eac_usermode_*.dll` inside `C:\Windows\System32`, launcher IPC. |
| **Match idle (recommended)** | Steady-state EAC cadence: service → driver IOCTL churn, memory-region scan triggers, HWID re-reads. **This is the phase the gap is asking about.** |
| **Loading screen / loadout change** | One-off bursts (image loads, module scans). The analyzer flags these as `BR` (burst) via cv ≥ 1.5. |

For the *scan-interval* reading in G024's spec: the correct phase is **match
idle**. Launch Fortnite, drop into a creative map or Battle Royale lobby,
park character, let `-DurationSeconds 1800` run to completion.

---

## Output layout per run

```
captures/<yyyyMMdd_HHmmss>/
├── G024_eac.pml                   # ProcMon binary backing file
├── G024_eac.csv                   # CSV export (UTF-16 LE, procmon default)
├── G024_manifest.json             # Capture metadata (host, timings, sizes, filter path)
├── G024_result_summary.json       # Aggregate: totals, top-20 heartbeats, per-process counts
├── G024_result_patterns.csv       # One row per detected (proc, op, path_bucket) pattern
└── G024_result_report.txt         # Human-readable top-N report
```

### Reading `G024_result_patterns.csv`

| Column | Meaning |
|---|---|
| `process` | Process Name as seen by ProcMon. |
| `operation` | ProcMon operation (e.g. `RegQueryValue`, `CreateFile`, `IRP_MJ_DEVICE_CONTROL`, `TCP Send`). |
| `path_bucket` | Path with rotating/random fragments collapsed: `eac_usermode_<rand>.dll` → `eac_usermode_*.dll`, numeric tails → `N`, GUIDs → `{GUID}`, pipe PIDs → `{PID}`. |
| `count` | Total events in this pattern. |
| `delta_count` | `count - 1` (number of inter-event intervals). |
| `mean_ms`, `median_ms`, `p10_ms`, `p90_ms`, `stdev_ms` | Inter-event delta statistics. |
| `cv` | `stdev / mean`. Low = periodic, high = bursty. |
| `is_heartbeat` | `True` when `cv ≤ 0.30` AND `count ≥ --min-count` (default 10) AND `mean ≥ 10 ms`. |
| `is_burst` | `True` when `cv ≥ 1.5` AND `count ≥ --min-count`. |
| `inferred_freq_hz` | `1000 / mean_ms` when `is_heartbeat`, else blank. |
| `first_offset_s`, `last_offset_s` | Seconds from capture start to first / last sighting. |

---

## Risks and reversals

| Change | Reversible? | Reversal |
|---|---|---|
| ProcMon loads `PROCMON24` kernel driver during capture. | **Yes, automatic.** ProcMon's `/Terminate` (called on orderly exit and by the script after capture) unloads the driver and deregisters the service. | If procmon was force-killed, run `sc.exe stop PROCMON24 && sc.exe delete PROCMON24` from an elevated prompt. |
| ProcMon downloaded into `dynamic_capture\tools\ProcessMonitor\` (if not already installed). | Yes. | Delete the folder. |
| Backing file `.pml` written to `captures\<ts>\`. Can be hundreds of MB. | Yes. | Delete the folder. |
| Filter `.pmc` regenerated on every run that doesn't already have one. | Yes. | Delete `G024_eac_filters.pmc`; next run rebuilds. |
| **No** registry change outside ProcMon's own ephemeral service key. **No** network egress. **No** modification to EAC itself. | — | — |

Nothing here is "META7-like" — no hooks installed, no tampering with EAC
binaries, no TLS proxying. The capture is purely passive observation via a
Microsoft-signed, signed-kernel-driver-backed tool.

### Data handling (per CLAUDE.md)

Captures contain live HWID fragments, PnP GUIDs, process list, module paths
— the exact OPSEC concern flagged as meta-gap #13 in the master report. All
outputs land under `dynamic_capture\captures\<ts>\` and never leave the
local machine. Nothing is uploaded, no telemetry is phoned home. Before
sharing any `.csv` or `_report.txt` with anyone outside this analysis, grep
for `HWID`, `S-1-5-21-*` SIDs, serial numbers, and the local username.

---

## Verification checklist (per CLAUDE.md "verify what you ship")

- [x] `G024_build_pmc.py` round-trips: `python G024_build_pmc.py` → 1646 bytes, 26 rules → `procmon_parser.load_configuration()` re-parses to 26 rules with the expected columns/relations/actions.
- [x] `G024_capture_procmon.ps1` passes `System.Management.Automation.Language.Parser::ParseFile` with 0 errors.
- [x] `G024_analyze_timing.py` passes `ast.parse` and executes end-to-end on a 281-row synthetic ProcMon CSV: produces `G024_result_summary.json`, `G024_result_patterns.csv`, `G024_result_report.txt`; correctly identifies a 100 ms heartbeat (freq=10.0 Hz, cv=0.004) and collapses `eac_usermode_<rand>.dll` into `eac_usermode_*.dll`.
- [ ] Live 30-min capture against a running Fortnite session — **not run from this session**; Sam executes it when ready.

---

## Troubleshooting

**"[G024] ERROR: this script must run elevated."**
Right-click PowerShell → *Run as administrator*. ProcMon needs to load
`PROCMON24.SYS`; a non-admin shell cannot.

**"procmon did not produce the backing file"**
Means `Procmon64.exe` exited without writing. Usually EULA not accepted
somewhere earlier (but `/AcceptEula` is on every invocation) or the backing
file path is inside a protected directory. The script writes under
`C:\Users\user\Downloads\eac\dynamic_capture\captures\<ts>\`, which is
user-writable; check for Defender / another EDR blocking the write.

**"procmon CSV export failed"**
`.pml` was produced but `/OpenLog ... /SaveAs ...` didn't. Open the `.pml`
manually in Procmon.exe GUI and `File → Save → All events → CSV` to work
around.

**"no rows survived the EAC filter"**
Means the capture window didn't overlap with EAC activity. Rerun while
Fortnite / EasyAntiCheat_EOS service is actually running.

**"ProcMon CSV missing expected column(s)"**
ProcMon's CSV export is configurable. If someone changed the default column
layout, this fires. Open Procmon GUI → `Options → Select Columns` → ensure
at minimum: Time of Day, Process Name, PID, Operation, Path.

**UTF-16 vs UTF-8 CSV**
ProcMon writes UTF-16 LE with BOM when the destination filename ends in
`.CSV` and UTF-8 for `.XML`. The analyzer auto-detects both.

---

## Reference

- ProcMon command-line reference (as of v3.95):
  `Procmon64.exe /? ` — prints help. Key switches used here:
  `/AcceptEula`, `/Quiet`, `/Minimized`, `/BackingFile`, `/LoadConfig`,
  `/Runtime`, `/Terminate`, `/OpenLog`, `/SaveAs`.
- `procmon-parser` (pypi): the .pmc / .pml format reverse-engineered as a
  construct grammar. Used here for config serialization only; logs are
  consumed via ProcMon's own CSV export because streaming .pml is slower
  than streaming CSV for 300 MB captures.
- Related runbook script in repo: `runbook/12-capture-procmon.ps1` — the
  "unfiltered + prompt-stop" variant Sam already had. G024 adds the filter
  config, the automatic timed runtime, and the cadence analyzer.
