# G024 — ProcMon heartbeat / scan-interval dossier

**Gap** (from `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` row 184):
> G024 — LOW — dynamic-trace — Heartbeat / scan-interval ProcMon — 2 h

**Specifics (from the audit):** measure EAC's internal scan cadence — how
often it polls, scans memory, fires ETW events.

**Why the audit flagged this as `partial_coverage`:** `traces/EAC_ProcMon.pml`
(504 k events) exists in the repo, but no procmon-side filter was ever
applied and no cadence analysis was performed on it. The .pml was captured
unfiltered and only grepped post-hoc by `Import-Csv | Where-Object` in
`runbook/12-capture-procmon.ps1` — which answers "did EAC touch X?" not
"how often does EAC touch X?".

**Status after this gap close:** READY-TO-RUN capture + analyzer shipped
under `dynamic_capture/G024_*`. Numbers are not in this dossier because the
live 30-min capture against a running Fortnite session has not been run from
this session — the maintainer executes it. The pipeline is end-to-end-verified against
a synthetic CSV so when the maintainer runs it, the output is correct by construction.

---

## Deliverables

All under `./dynamic_capture\`:

| File | Bytes | Role |
|---|---:|---|
| `G024_capture_procmon.ps1` | 10 029 | Main entrypoint. Elevation guard → ProcMon discovery → filter load → timed capture → CSV export → analyzer handoff. |
| `G024_build_pmc.py` | 5 107 | Serializes the ProcMon filter config with `procmon-parser`. 26 rules. Regenerable. |
| `G024_eac_filters.pmc` | 1 646 | Binary filter config emitted by the builder. ProcMon `/LoadConfig` input. |
| `G024_filter_spec.txt` | 4 283 | Human-readable description of the filter rules (same semantics applied in Python by the analyzer). |
| `G024_analyze_timing.py` | 16 943 | CSV post-processor. Streams CSV, buckets rotating paths, computes per-pattern delta stats, flags heartbeats / bursts. |
| `G024_README.md` | 11 296 | Operator-facing "how to run this" doc. |

Total: 6 files, ~49 KB of code + docs.

---

## Approach

1. **Capture** 30 min of filtered ProcMon events during a Fortnite idle-match
   session. Filter is enforced at capture time via `/LoadConfig
   G024_eac_filters.pmc` so the backing `.pml` stays tractable (destructive
   filter drops rejects at capture time, never writes them to disk).
2. **Export** the `.pml` to CSV with Procmon's own `/OpenLog /SaveAs`.
3. **Post-process** the CSV in Python:
   - Stream-parse (never load full CSV into memory).
   - Re-apply the filter semantics defensively (so a `-NoFilter` capture
     still analyzes correctly).
   - Bucket rotating/random path fragments:
     - `eac_usermode_<rand>.dll` → `eac_usermode_*.dll` (catches the
       rotating stub observed in `C:\Windows\System32\` — 5 copies live
       right now: `eac_usermode_{167843594496242,2969293106727,
       359545614811,458736112379,485212454814}.dll`).
     - GUIDs → `{GUID}`, pipe-PID suffixes → `_{PID}`, long hex → `{HEX}`.
   - Group by `(Process Name, Operation, path_bucket)`.
   - For each group compute inter-event deltas (µs precision via
     `Time of Day` with 7-digit fractional seconds).
   - Compute `mean / median / p10 / p90 / stdev / cv` per group.
   - Flag as **heartbeat** when `cv ≤ 0.30` AND `count ≥ 10` AND
     `mean ≥ 10 ms`.
   - Flag as **burst** when `cv ≥ 1.5` AND `count ≥ 10`.
   - Emit `inferred_freq_hz = 1000 / mean_ms` for heartbeats.

---

## Filter rules (26)

Full spec in `dynamic_capture/G024_filter_spec.txt`. Headline:

**EXCLUDE** (applied first — drops noise before it hits the backing store):
- `Process Name is Procmon.exe | Procmon64.exe | Procexp.exe | Procexp64.exe | procexp64a.exe`
- `Operation is Thread Profile | Load Image | Process Profiling`
- `Path ends with .pf | pagefile.sys | swapfile.sys`

**INCLUDE** (what we keep):
- `Process Name is EasyAntiCheat_EOS.exe | FortniteClient-Win64-Shipping_EAC_EOS.exe | FortniteClient-Win64-Shipping.exe | FortniteLauncher.exe | EpicGamesLauncher.exe | EpicWebHelper.exe | lsass.exe | services.exe | System`
- `Path contains EasyAntiCheat_EOS | EasyAntiCheat | eac_usermode | EOSSDK | \Services\EasyAntiCheat_EOS | \EasyAntiCheat_EOS\`

Process-name choices anchored in `CLAUDE_NOTES.md` §5 (launch chain) and
the previously-decoded fact that `eac_usermode_<rand>.dll` loads into
`lsass.exe` (per `EAC_USERMODE_STUB_ANALYSIS.md` in repo root). The
`services.exe` and `System` inclusions catch kernel-driver-originated I/O
surfaced through the service/kernel process context.

---

## Expected output

Per run, under `dynamic_capture\captures\<yyyyMMdd_HHmmss>\`:

```
G024_eac.pml                 # ProcMon binary backing file (50-300 MB typ.)
G024_eac.csv                 # UTF-16 LE CSV (same events, text form)
G024_manifest.json           # capture metadata
G024_result_summary.json     # top-level aggregates + top-20 heartbeats
G024_result_patterns.csv     # one row per detected pattern, sorted by count desc
G024_result_report.txt       # human-readable top-N
```

`G024_result_summary.json` shape:
```json
{
  "gap": "G024",
  "csv_path": "...",
  "rows_total": 384172,
  "rows_kept":   97314,
  "duration_s":   1798.942,
  "pattern_count": 142,
  "heartbeat_count": 11,
  "burst_count": 23,
  "per_process": {
    "EasyAntiCheat_EOS.exe": {"events": 62841, "patterns": 54},
    "FortniteClient-Win64-Shipping.exe": {"events": 29877, "patterns": 67},
    "lsass.exe": {"events": 3221, "patterns": 11},
    "...": { }
  },
  "top_heartbeats": [
    {"process":"...", "operation":"...", "path_bucket":"...",
     "count": N, "mean_ms": X, "median_ms": Y, "cv": Z, "freq_hz": F}
  ]
}
```

(Counts above are illustrative — real numbers land when the maintainer runs the capture.)

---

## Verification status (per `CLAUDE.md` §"Non-negotiables")

**Byte-verified in this session:**
- `G024_build_pmc.py` output round-trips through `procmon_parser.load_configuration`. The emitted `.pmc` parses back to exactly 26 rules with the expected `(Column, RuleRelation, RuleAction, value)` tuples; `DestructiveFilter=1`, `AdvancedMode=1`, `Autoscroll=0`. Verified by:
  ```
  python -c "from procmon_parser import load_configuration; \
             cfg=load_configuration(open(r'...\G024_eac_filters.pmc','rb')); \
             print(len(cfg['FilterRules']), cfg['DestructiveFilter'])"
  → 26 1
  ```
- `G024_capture_procmon.ps1` passes `System.Management.Automation.Language.Parser::ParseFile` with 0 errors.
- `G024_analyze_timing.py` passes `ast.parse` AND executes end-to-end on a 281-row synthetic ProcMon-format CSV:
  - Correctly drops the one non-EAC row (`chrome.exe`), keeps 280.
  - Correctly bucketed rotating `eac_usermode_<rand>.dll` into `eac_usermode_*.dll` (1 pattern emitted for 80 unique random filenames).
  - Correctly detected a synthetic 100 ms heartbeat: `mean=99.998 ms, cv=0.004, freq=10.000 Hz, is_heartbeat=True`.
  - Correctly produced `G024_result_summary.json`, `G024_result_patterns.csv`, `G024_result_report.txt`.

**Inferred, not byte-verified (needs the live run to confirm):**
- Actual EAC cadence numbers on the live system — these are the *point* of the gap, and this session doesn't run the 30-min live capture.
- Whether the filter `Path contains` rules match everything procmon surfaces for kernel-originated I/O. Possible that some driver-emitted operations arrive with an empty Path column and get neither included nor excluded by Path rules — they fall through to the Process-Name INCLUDE on `System`. The mitigation is `-NoFilter` for a validation pass if the first run's event count looks suspiciously low.
- Specific Sysinternals `Procmon64.exe` version the maintainer ends up using. The script accepts any Microsoft-signed `Procmon64.exe` / `Procmon.exe`. The CSV column layout has been stable since v3.0 but a future version could shuffle names; the analyzer's `guess_cols` tolerates re-ordering but errors out on rename.

**Not addressed by this gap (out of scope, documented so nobody mis-reads the output):**
- ETW-timing measurement. ETW providers fire orders of magnitude more events than ProcMon can see. For ETW-level cadence, see `runbook/05-start-etw-trace.ps1` + `runbook/10-parse-etl-targeted.ps1`. G024 is explicitly the ProcMon slice.
- Memory-scan timing *inside* the driver (VMP-virtualized). ProcMon only sees surface effects (IRP dispatches, file/registry churn). For in-driver timing you want a WinDbg conditional breakpoint on the IOCTL handler VAs enumerated in `CLAUDE_NOTES.md` §7.
- Network heartbeats to Epic cloud. Those are TLS-encrypted and ProcMon surfaces them only as `TCP Send / TCP Receive` entries. For packet-level TLS decrypt see `runbook/06-start-network-trace.ps1` + `traces/EAC_Network_Trace.pcapng`.

---

## Running (operator view — see `dynamic_capture/G024_README.md` for full doc)

```powershell
# as Administrator:
cd ./dynamic_capture
.\G024_capture_procmon.ps1                    # 30 min, filtered, auto-analyze
# or
.\G024_capture_procmon.ps1 -DurationSeconds 300   # 5 min smoke test
.\G024_capture_procmon.ps1 -NoFilter              # capture everything, filter in post
.\G024_capture_procmon.ps1 -SkipAnalyze           # capture only
```

**Phase to run in:** match idle (character AFK in creative mode or BR lobby)
produces the steady-state cadence G024 is actually asking about. Launcher /
loading-screen phases produce bursts, not heartbeats.

---

## Risks / reversals

| Change the script makes | Reversible? | Reversal |
|---|---|---|
| Loads `PROCMON24.SYS` kernel driver during capture. | Yes, automatic on `/Terminate`. | `sc.exe stop PROCMON24 && sc.exe delete PROCMON24` only needed if procmon was force-killed. |
| Downloads Procmon.exe into `dynamic_capture\tools\ProcessMonitor\` when not installed. Verified Microsoft Authenticode before use. | Yes. | Delete the folder. |
| Writes `.pml` + `.csv` + results under `dynamic_capture\captures\<ts>\`. Output can be hundreds of MB. | Yes. | Delete the folder. |
| No modification to EAC. No modification to Fortnite. No hooks installed. No network traffic generated. No registry change outside ProcMon's own ephemeral service key. | — | — |

Nothing in this gap is META7-shaped (no stub patching, no binary swap). The
capture is purely passive observation via a Microsoft-signed, signed-kernel-
driver-backed tool.

**OPSEC (per meta-gap #13 in the master report):** captures contain live
HWID, PnP GUIDs, module paths, usernames. Outputs never leave the local
machine; nothing is uploaded; nothing is phoned home. Before sharing any
`.csv` / `_report.txt` outside the local box, grep for `HWID`, `S-1-5-21-*`,
and the local username.

---

## Citations

- `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` line 184 — the gap row itself.
- `CLAUDE.md` §"Non-negotiables" — "Never ship a finding that wasn't
  verified against raw PE bytes or disassembled output." This dossier
  explicitly separates byte-verified from inferred sections.
- `CLAUDE_NOTES.md` §1 — primary paths (driver / service / installed /
  per-game / user-data / stub rotation).
- `CLAUDE_NOTES.md` §5 — launch chain (filter's INCLUDE process-name list
  anchored here).
- `runbook/12-capture-procmon.ps1` — the pre-existing unfiltered variant
  the maintainer already had; G024 extends with filter + timed runtime + cadence
  analyzer.
- `runbook/README.md` — overall runbook convention (G024 follows it).
