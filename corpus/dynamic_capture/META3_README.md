# META3 — EAC version-history timeline (dynamic capture)

Gap source: `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` meta-gaps §CRITICAL item 3:

> "No version-history / timeline drift of EAC builds. Only the current build
> is dossier'd. Winbindex + VT historical hashes + `anticheatlauncher.log`
> rotation data all exist but no diff against older builds — so 'novel'
> claims can't be validated as 'novel.'"

## What this pipeline does

Two Python scripts, one PowerShell orchestrator:

1. **`META3_collect_history.py`** — assembles a SHA256-addressed corpus of
   every historical EAC binary reachable without a paid external service.
   Output: `dynamic_capture/collected/<sha256>/<basename>`.

2. **`META3_build_diff_matrix.py`** — eats the collected corpus, parses
   each PE via `pefile`, emits:
   - `diff/diff_matrix.csv` — one row per unique binary with version,
     timestamp, entrypoint, PDB GUID, section count, import-DLL count,
     export count, strings count, PDB path.
   - `diff/<family>/fileversion_diff.md` — VS_FIXEDFILEINFO + PE header
     churn across every build of that family (driver, bdll, adll, svc_exe,
     setup_exe, eossdk, stub, legacy, payload).
   - `diff/<family>/sections_diff.md` — section layout + raw hash drift
     between adjacent versions (sorted by TimeDateStamp).
   - `diff/<family>/imports_diff.md` — per-adjacent-pair IAT drift: added
     / removed DLLs, per-DLL added / removed function names.
   - `diff/<family>/strings_diff.md` — ASCII+UTF-16LE string-table drift
     pulled from `.rdata` and `.data`. Filter: letter-run ≥ 4 chars AND
     no non-letter run ≥ 10 chars AND total length ≤ 1 KiB (keeps VMP
     pack noise + .rsrc bitmap stripes out).
   - `diff/<family>/parsed.json` — full per-binary PE field dump.
   - `diff/summary.md` — one-page synthesis.

3. **`META3_run.ps1`** — runs collector then diff builder, prints the
   result paths. Exit codes: 0 ok, 2 collection failed, 3 diff failed.

## Why not Winbindex

The original recipe pointed to Winbindex
(https://winbindex.m417z.com) for historical builds. Winbindex **does not
index EAC** — it only tracks files shipped through Windows Update. The
collector probes Winbindex anyway (so a future scope change is caught),
but the probe result is a documented negative. Confirmed 2026-12-05:

- `GET /data/filenames.json` returns a 1.9 MB array, grepping for
  `easyanti` finds zero EAC-family names (only incidental substring hits
  like `oleaccrc.dll`).
- `GET /data/by_filename_compressed/easyanticheat_x64.sys.json.gz` → 404.
- `GET /data/by_filename_compressed/EasyAntiCheat_EOS.sys.json.gz` → 404.
- `GET /data/by_filename_compressed/easyanticheat_x64.eac.json.gz` → 404.
- `GET /data/by_filename_compressed/easyanticheat.sys.json.gz` → 404.

Full probe record is written to `collected/winbindex_probe.json` on every
run.

Historical EAC lives in:
- **the user's own filesystem** — `C:\Program Files\...`, old Fortnite
  installs under `%LocalAppData%\Fortnite*`, backup `%AppData%\EasyAntiCheat\`
  rotation logs, and any `C:\Windows\System32\eac_usermode_*.dll`
  shards the driver dropped (rotating per `AI_STATE.md`)
- **VirusTotal** — via `/api/v3/files/{sha256}` → metadata only (first_seen,
  signature chain, PE timestamp). Binary download requires paid VT. Needs
  `VT_API_KEY` env var.
- **MalwareBazaar** — via `query=get_info&hash={sha256}`. Auth-Key'd. Needs
  `MB_AUTH_KEY` env var.
- **Local `anticheatlauncher.log` rotation** — every Fortnite launch writes
  a `backup-YYYY.MM.DD-HH.MM.SS.log` under
  `%AppData%\EasyAntiCheat\<productid>\<deploymentid>\`. Parsing those logs
  gives a first-seen / last-seen timeline per bootstrapper version even
  when no older binary survived on disk.

## Prerequisites

- **Python** ≥ 3.9 on PATH. Stdlib only for collection; `pefile` for diff.
- **pefile** — already installed in this project (see `AI_STATE.md`).
  If missing: `pip install pefile`.
- No admin rights. No driver load. No game must be running.
- **Optional** external enrichment:
  - `$env:VT_API_KEY = "<virustotal api key>"` — enables VT metadata.
    Public-tier rate limit: 4 requests/minute, 500/day. Script sleeps 16 s
    between hashes to stay inside it.
  - `$env:MB_AUTH_KEY = "<malwarebazaar auth key>"` — enables MB metadata.

## Runtime

- Collector cold run: 1-5 min depending on how large `C:\Program Files` is
  and how many backup logs sit in `%AppData%\EasyAntiCheat\`. Rerun-safe,
  skips files whose SHA256 is already under `collected/`.
- Diff builder: 10-60 s per 100 MB of corpus (pefile is CPU-bound on the
  `pefile.PE(fast_load=False)` parse; section data read is the slow leg).

## Output layout (after a full run)

```
dynamic_capture/
  META3_collect_history.py
  META3_build_diff_matrix.py
  META3_run.ps1
  META3_README.md
  collected/
    collected_manifest.json         # all paths found, all hashes, sources
    launcher_log_summary.json       # bootstrapper-version timeline
    winbindex_probe.json            # negative-hit proof
    virustotal_metadata.json        # only when VT_API_KEY set
    malwarebazaar_metadata.json     # only when MB_AUTH_KEY set
    <sha256>/
      <original-basename>           # canonical copy, deduped by SHA256
    ...
  diff/
    diff_matrix.csv
    summary.md
    driver/
      fileversion_diff.md
      imports_diff.md
      sections_diff.md
      strings_diff.md
      parsed.json
    bdll/           ...
    adll/           ...
    svc_exe/        ...
    setup_exe/      ...
    eossdk/         ...
    stub/           ...
    legacy/         ...
    payload/        ...
```

## How to run

PowerShell (recommended):

```powershell
cd C:\Users\user\Downloads\eac\dynamic_capture
.\META3_run.ps1
```

Or the two phases manually:

```powershell
python .\META3_collect_history.py          # collect
python .\META3_build_diff_matrix.py        # diff

# With VT enrichment:
$env:VT_API_KEY = "<your vt api key>"
python .\META3_collect_history.py

# Skip flags (useful when iterating on the diff builder):
python .\META3_collect_history.py --skip-local --skip-winbindex
```

## What a smoke test on the current install produced (2026-12-05)

| Family    | Builds found | Notes |
|-----------|--------------|-------|
| driver    | 1            | EasyAntiCheat_EOS.sys `3eabcfe9...` 1.5.9 Core.pdb |
| bdll      | 1            | EasyAntiCheat_EOS.dll `c4d06ee4...` (no VS_FIXEDFILEINFO — unsigned) |
| adll      | 1            | EasyAntiCheat.packed (1).dll `28b0756d...` (no VS_FIXEDFILEINFO) |
| svc_exe   | 1            | EasyAntiCheat_EOS.exe `0bbe6d48...` 1.5.9 |
| setup_exe | 1            | EasyAntiCheat_EOS_Setup.exe `b8f03456...` 1.5.3 (2026-03-17) — older than svc_exe (2026-09-09), prior-version evidence |
| eossdk    | 2            | 1.19.4300 (2026-09-28) → 1.20.4310 (2026-10-23) — one real version-pair diff |
| stub      | 1            | all 7 rotating `eac_usermode_*.dll` on disk hashed to one build |
| legacy    | 0            | this machine never ran pre-EOS EAC |

The eossdk 1.19 → 1.20 diff pulled real signals:
- CRYPT32.dll lost `CryptMsgGetParam`; WINTRUST.dll gained
  `WTHelperGetProvSignerFromChain` + `WTHelperProvDataFromStateData`.
- KERNEL32.dll churned 8 imports (dropped `IsDebuggerPresent`,
  `IsProcessorFeaturePresent`, `SetUnhandledExceptionFilter`,
  `UnhandledExceptionFilter`, `TerminateProcess`, `RtlCaptureContext`,
  `RtlLookupFunctionEntry`, `LocalAlloc`; added InitOnceBeginInitialize +
  condition-variable set — the exception-handling pivot).
- 5478 new ASCII strings including `HandleLoginStatusChanged`,
  `RenewalHttp401Plain (transient)`, `InvalidAuth (deployment/token
  binding failure, not a lease loss)`, `Vp9FrameBuffers…` — new
  Vp9 decoder path and new EOS auth-renewal state machine.

That's the first byte-verified build-to-build drift in the dossier.

## OPSEC — what this writes vs doesn't

Script output is **local only**. Nothing is uploaded, nothing phones home.
Specifically:

- `anticheatlauncher.log` lines are parsed only for (a) bootstrapper
  version, (b) CDN URL. Everything else from the log is dropped before it
  reaches disk.
- The redactor zeroes out `C:\Users\<name>\` paths, GUIDs, UserId,
  SessionId, AccountId, MachineId, Destination-IP. Review the pattern set
  in `META3_collect_history.py` `REDACT_PATS` before running if the user
  cares about additional identifiers.
- DeploymentId is preserved — it is a per-product GUID (prod-fn == public
  Fortnite deployment), not a per-machine identifier.
- VT + MB enrichment is opt-in behind env vars. When off, the only outbound
  traffic is one `GET winbindex.m417z.com/data/filenames.json` + ≤ 10
  `GET winbindex.m417z.com/data/by_filename*/...` probes, all static
  CDN-backed GETs.

## Irreversible operations — none

The pipeline does not call drivers, does not modify services, does not
delete, does not rename, does not elevate. Rerun is idempotent (SHA256
dedupe on the collected/ side; full overwrite on the diff/ side).

## Known limits

- Static + metadata only. Does not download closed-source VT samples.
  `VT_API_KEY` support fetches first-seen timestamps + signature chain;
  the binary itself still has to come from local disk or a paid VT tier.
- `.eac` payload files (CDN-served modules) rarely survive on disk — they
  live only in process memory. A full archaeological run requires
  pairing this script with the live-dump workflow already shipped under
  `tools/dumps/` (adll_loaded.dmp / adll_loaded_v2.dmp).
- The ASCII-string filter is heuristic. Real strings slip occasionally
  (short status tokens with a mixed symbol/letter balance can get
  dropped); VMP residue strings occasionally slip in. The matrix-level
  signals (imports, sections, PDB GUID, timestamp) are byte-exact and do
  not depend on the heuristic.
- `pefile` is required; capstone is not. The diff builder does not
  disassemble — that is the static-reverse pipeline's job.

## Citations

- Audit gap text: `../AUDIT_2026-12-05_MASTER_GAP_REPORT.md` line 135.
- Project rules: `../CLAUDE.md`, `../AI_STATE.md`.
- Current-install hashes (verified 2026-12-05, byte-measured via
  `hashlib.sha256` over the raw file):
  - EasyAntiCheat_EOS.sys — `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b`
  - EasyAntiCheat_EOS.exe — `0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9`
  - EasyAntiCheat_EOS.dll — `c4d06ee450c2770588416228a5692265c68e9ae7cb199b19c19c8af8784b5dc0`
  - EasyAntiCheat.packed (1).dll — `28b0756d2be21386ae826511deafec906976cf7e10db6e34856ad3b863ecd6e7`
- Winbindex negative-hit probes: logged to `collected/winbindex_probe.json`
  on every run.
