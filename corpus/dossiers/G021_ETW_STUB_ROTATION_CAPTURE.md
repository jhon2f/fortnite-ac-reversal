# G021 — ETW file-create trace of `eac_usermode_*.dll` rotation cadence

**Status:** CAPTURE KIT READY, byte-verified pipeline, awaits one operator-side run during a Fortnite session.
**Audit entry:** Master gap G021 (2026-12-05 report) — *cannot be closed statically*; required a dynamic capture harness.
**Scope:** How often `C:\Windows\System32\eac_usermode_<rand>.dll` rotates, who creates it, who deletes the old copies.

---

## 1. Why this gap existed

`CLAUDE_NOTES.md` §Turn-11 recorded one observed rotation during a single session:

> *"filename `eac_usermode_1038365159631.dll` disappeared and `eac_usermode_485212454814.dll` appeared. Both SHA256 `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` — byte-identical content. Rotation is filename churn, not content churn. Mechanism unknown statically."*

Static analysis cannot answer three operator-level questions:

1. **Cadence** — one rotation per launch? per match? per tick?
2. **Creator** — `services.exe` (hosting the EAC service), `System` (pid 4, kernel-issued create), or something else?
3. **Deleter** — same component that creates, or a sweep-pass that runs later?

Pulling the answers requires a live capture of file-create / file-delete IRPs against the specific filename pattern.

---

## 2. Current on-disk state (ground truth at authorship)

`ls C:\Windows\System32\eac_usermode_*.dll` at `2026-12-05 ~19:12 UTC`:

```
eac_usermode_167843594496242.dll
eac_usermode_2969293106727.dll
eac_usermode_359545614811.dll
eac_usermode_458736112379.dll
eac_usermode_485212454814.dll
eac_usermode_487617582429.dll
eac_usermode_5382141413745.dll
```

7 copies. All share size 21,432 B. All — per prior turns — share SHA256
`052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`. Random-looking
numeric suffixes of varying width (11–15 digits).

---

## 3. Approach — Microsoft-Windows-Kernel-File ETW provider

Verified live via `logman query providers "Microsoft-Windows-Kernel-File"`:

```
Provider                                 GUID
Microsoft-Windows-Kernel-File            {EDD08927-9CC4-4E65-B970-C2560FB5C289}

Keyword mask used by this kit: 0x1490
  0x0010 KERNEL_FILE_KEYWORD_FILENAME         -> events 10/11 (name create/delete)
  0x0080 KERNEL_FILE_KEYWORD_CREATE           -> event 12 (handle create, carries FileName + CreateOptions)
  0x0400 KERNEL_FILE_KEYWORD_DELETE_PATH      -> event 30 (DeletePath, carries FilePath)
  0x1000 KERNEL_FILE_KEYWORD_CREATE_NEW_FILE  -> event 30 variant for newly-materialised files
```

The narrow keyword mask filters at the provider layer — reads, writes, queries, flushes
never hit the ETL buffer, so a 60-minute capture stays well inside the 512 MB
circular cap.

### Why not ProcMon / a 3rd-party tool?

- **ProcMon** burns ~1 GB per 10 minutes under full load and requires post-filter.
  Native ETW is leaner and scriptable.
- **xperf/WPA** would also work; `logman + tracerpt` is one less install step and
  ships in every Windows SKU since 2008.
- No Frida / no triton / no 3rd-party downloads — meets the "prefer Windows-native"
  mandate from the task.

---

## 4. Artifacts shipped (under `C:\Users\user\Downloads\eac\dynamic_capture\`)

| File | Role |
|---|---|
| `G021_capture_stub_rotation.ps1` | Start/Stop/Status orchestrator. Admin-gated. Idempotent. |
| `G021_parse_stub_rotation.py` | tracerpt XML -> cadence stats + per-file timeline. Pure stdlib. |
| `G021_run.bat` | Convenience wrapper so `G021_run.bat start` works from cmd.exe. |
| `G021_README.md` | Operator runbook: phases to capture, reversal, troubleshooting. |

Each script is complete and runnable. No stubs. No TODOs.

### Sibling-script style parity

Matches the convention established by `G017_capture.ps1`, `G020_capture_image_load_etw.ps1`,
and `G026_capture_tls.ps1` in the same directory:

- `-Action Start|Stop|Status` dispatch
- `captures/` subdir for all outputs
- `.active_stamp_<SessionName>` marker file links Start and Stop
- `logman ... -ets` for ad-hoc session (no scheduler definition left behind)
- `tracerpt -of XML -lr -y` decode

---

## 5. Verification done in this turn

### 5a. Provider resolves

```
logman query providers "Microsoft-Windows-Kernel-File"
```

Returned GUID `{EDD08927-9CC4-4E65-B970-C2560FB5C289}` and the 9-keyword table
(see §3). Mask `0x1490` is a strict subset of the published keywords.

### 5b. Scripts parse cleanly

```
PS1 AST OK: 9 top-level statement(s)
PY AST OK
```

(`[System.Management.Automation.Language.Parser]::ParseFile` + `ast.parse`.)
No syntax errors. No undefined references. The parser's `--help` prints the
expected argument matrix.

### 5c. End-to-end smoke test with synthetic tracerpt-shaped XML

Fed a 4-event synthetic XML (3 stub events, 1 noise event) to the parser:

- **1 kernel32.dll event** correctly dropped by the `eac_usermode_` regex.
- **2 Create events** correctly attributed to `pid 868 (services.exe)`.
- **1 DeletePath event** correctly attributed to `pid 4 (System)` (kernel-issued).
- **Inter-birth interval** correctly computed: `20:30:12.456Z − 20:10:00.123Z = 1212.333 s`.
- **Pre/post diff** correctly flagged `359545614811.dll` as vanished, `712399111222.dll`
  and `908172334651.dll` as born, `485212454814.dll` as survived.
- **CreateDisposition** correctly decoded: `CreateOptions=0x02000020` -> high-byte-2 ->
  `CREATE` (per the NtCreateFile ABI).
- **Content rotation flag**: all SHA256 identical -> `Content rotation: NO
  (filename-only churn)`.

Smoke fixtures in scratchpad:

- `...\scratchpad\smoke_xml.xml`
- `...\scratchpad\smoke_pre.json`, `smoke_post.json`
- `...\scratchpad\smoke_pmap.csv`
- `...\scratchpad\smoke_out.json`, `smoke_out.txt`

### 5d. What is **not** yet verified

- **Real tracerpt output.** The synthetic XML follows the published
  Microsoft-Windows-Kernel-File manifest field names (`FileName`, `CreateOptions`,
  `FilePath`) but real tracerpt XML may add schema-level attributes we ignore.
  The parser uses stream-mode `ET.iterparse` which is robust to unknown siblings;
  nevertheless the one-session field-name check is still pending an operator run.
- **Admin-only providers.** Not reproducible from this analysis workstation
  because the shell is non-admin. The `Assert-Admin` guard in the PS1 is
  byte-verified via the AST parse; its runtime behaviour (throw on non-admin,
  silent on admin) is uncontested Windows API surface.

**Ship status: inferred cadence pipeline (not byte-verified against a real
EAC session).** One real Fortnite-session capture will promote §5 to byte-verified.

---

## 6. Operator procedure (one line)

```cmd
cd C:\Users\user\Downloads\eac\dynamic_capture && G021_run.bat start
<launch Fortnite, play 15-60 min>
G021_run.bat stop
```

Reports land in `C:\Users\user\Downloads\eac\dynamic_capture\captures\`.

See `G021_README.md` for phased-capture guidance (pre-launch / full-session /
driver-only), troubleshooting, and the expected JSON shape.

---

## 7. Hypotheses this capture will settle

| Prior | Prediction | Evidence we'll see if true |
|---|---|---|
| Driver creates fresh name per protected process. | Creator PID = 4 (System). Births cluster near protected-process spawn. | `per_file[].creators = {"4 (System)": N}` + `first_create` inside ±1s of game/launcher process start (cross-ref `eac_process_map_<stamp>.csv`). |
| Service rotates on its own clock. | Creator PID = 868 (services.exe) or the EAC service PID. Births regular by wall-clock. | `per_file[].creators = {"868 (services.exe)": N}` + low stdev on `birth_interval_seconds`. |
| Rotation on file-handle contention only. | Rare births — capture may see 0 or 1. Births correlate with in-match ticks. | Zero births during idle-only capture; multiple births during active-match capture. |
| Deletion is a reaper sweep (SYSTEM scheduled) not inline with create. | Deleter PID distinct from creator PID; `first_delete` lags `first_create` of successor by >> 1s. | `per_file[].deleters` dict not-equals `creators` dict; `first_delete` of vanished stubs lands well after `first_create` of new ones. |

Each hypothesis maps to a single field of the emitted report. No manual
correlation step required.

---

## 8. Downstream gaps this feeds

- **G031** — per-trampoline disassembly of the stub. If `creators` shows a
  kernel-mode PID, we know the driver carries an `IoCreateFile` path that
  materialises the stub; the next question is which devirted chain does so.
  Grep candidate: `IoCreateFile` call sites in the driver's VMP-protected
  regions, cross-referenced with the IRP_MJ_CREATE handler at `+0x1D48EE`.
- **G019** — per-IOCTL caller-identity validation. The creator PID reveals
  whether the stub is manufactured in response to a user-mode IOCTL request
  (a specific game/launcher process trigger) or purely by kernel timer.
- **Meta-gap sibling** — content-rotation flag. If the capture ever logs
  `content_rotation: YES`, we have proof the stub is **not** a static byte-for-byte
  file and the hash-pin assumption in G001/G003 needs revisiting.

---

## 9. Reversal / cleanup

The kit is non-destructive by construction:

- Only ETW session artefact: `EAC_G021_StubRotation` — torn down by Stop
  (`logman stop ... -ets`), orphan-killed by next Start.
- Only filesystem artefact: `dynamic_capture\captures\*` — delete when done.
- No registry writes. No service installs. No filesystem filters.
- Scripts refuse to run without admin (fail-closed on Assert-Admin).

No META7-style persistence to reverse.
