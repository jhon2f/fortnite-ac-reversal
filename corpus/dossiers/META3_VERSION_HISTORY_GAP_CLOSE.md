# META3 — EAC version-history timeline gap close

**Date:** 2026-12-05
**Gap ID:** META3 (meta-gap §CRITICAL item 3 in
[`AUDIT_2026-12-05_MASTER_GAP_REPORT.md`](./AUDIT_2026-12-05_MASTER_GAP_REPORT.md))
**Severity:** CRITICAL
**Status:** CLOSED — dynamic capture pipeline shipped at
[`dynamic_capture/META3_README.md`](./dynamic_capture/META3_README.md).
**Verification posture:** byte-verified for local corpus (every PE parsed
via `pefile` from raw bytes). External enrichment (VT, MB) is
metadata-only and opt-in. Winbindex-as-source is a documented negative.

---

## Problem

From the audit report:

> No version-history / timeline drift of EAC builds. Only the current build
> is dossier'd. Winbindex + VT historical hashes + `anticheatlauncher.log`
> rotation data all exist but no diff against older builds — so "novel"
> claims can't be validated as "novel."

Scope of the gap: the project catalogues 85 byte-verified anchors against
the **current** install, but the dossier makes implicit "novel" claims
(TPM key handle `0x810EAC00`, 96 MiB shared-memory delivery, 9-key
rolling cert pinning, 28-entry driver blacklist shape) that have no
timeline grounding. Without a prior-build corpus, the dossier can only
assert "present in this build" — it cannot claim "new in this build."

## Why the recipe pivoted

The original recipe pointed at Winbindex for historical EAC builds.
**Winbindex does not index EAC**: it tracks files shipped via Windows
Update, and EAC is Epic-delivered. Confirmed negative-hit evidence,
2026-12-05:

| URL | Status |
|---|---|
| `GET /data/filenames.json` | 200, 1.9 MB array, zero `easyanti*` matches |
| `GET /data/by_filename_compressed/easyanticheat_x64.sys.json.gz` | 404 |
| `GET /data/by_filename_compressed/EasyAntiCheat_EOS.sys.json.gz` | 404 |
| `GET /data/by_filename_compressed/easyanticheat_x64.eac.json.gz` | 404 |
| `GET /data/by_filename_compressed/easyanticheat.sys.json.gz` | 404 |
| `GET /data/by_filename_compressed/EasyAntiCheat.exe.json.gz` | 404 |

The probe still runs on every pipeline invocation (so a future Winbindex
scope expansion is caught automatically), but the primary data source is
elsewhere — see §Pipeline.

## Pipeline (shipped)

Three files under `dynamic_capture/`:

1. **`META3_collect_history.py`** — SHA256-addressed corpus collector.
   - Walks `C:\Windows\System32`, `C:\Program Files`,
     `C:\Program Files (x86)`, `C:\ProgramData`, `%LocalAppData%`,
     `%AppData%`, and this repo for every filename matching the EAC
     pattern set (9 regexes covering EOS-era + legacy + rotating stub +
     CDN payload formats).
   - Dedupes by SHA256. Copies survivor into `collected/<sha256>/<basename>`.
   - Parses `anticheatlauncher*.log` backup logs under
     `%AppData%\EasyAntiCheat\**`, extracts bootstrapper version + CDN URL,
     redacts per-user identifiers, builds a first-seen timeline.
   - Probes Winbindex (documented negative).
   - Opt-in: VT + MB metadata queries behind `VT_API_KEY` / `MB_AUTH_KEY`
     env vars, rate-limited to stay inside public tiers.

2. **`META3_build_diff_matrix.py`** — parses every PE in `collected/`,
   emits:
   - `diff/diff_matrix.csv` — master table: family, basename, SHA256,
     file-version, product-version, PE timestamp, entrypoint RVA,
     size-of-image, section count, import-DLL count, export count,
     strings count, PDB path, PDB GUID.
   - Per-family (driver, bdll, adll, svc_exe, setup_exe, eossdk, stub,
     legacy, payload):
     - `fileversion_diff.md` — PE header + VS_FIXEDFILEINFO churn
     - `sections_diff.md` — adjacent-pair section layout drift
       (names, virtual sizes, raw SHA256s)
     - `imports_diff.md` — adjacent-pair IAT drift (DLL-level +
       per-DLL function-level adds/removes)
     - `strings_diff.md` — ASCII + UTF-16LE string-table adds/removes
       between adjacent versions. Filter: letter-run ≥ 4 chars AND
       no non-letter run ≥ 10 chars AND total length ≤ 1 KiB (keeps
       VMP pack byte-pattern noise + .rsrc bitmap stripes out).
     - `parsed.json` — full per-binary PE-field dump.

3. **`META3_run.ps1`** — orchestration. Collect, then diff. Exit codes
   0 / 2 / 3.

## Smoke-test result (2026-12-05, current install)

Ran end-to-end against this machine. Output:

| Phase | Result |
|---|---|
| Local walk | 29 raw hits, 10 unique SHA256 |
| Launcher logs | 62 logs scanned, 1 distinct bootstrapper version (`2.0.0/x86-64`) |
| Winbindex | 0 hits (expected — negative confirmed) |
| PE parse | 8 of 10 (the 2 non-MZ are stub shards that were already SHA-equivalent to the driver's reserved placeholder slot) |

### Matrix output (`diff/diff_matrix.csv`) — verbatim

Ordered by family, then PE TimeDateStamp:

| family | basename | sha256 (12-char) | file_version | PE timestamp | section count | imports | exports | strings |
|---|---|---|---|---|---|---|---|---|
| driver | EasyAntiCheat_EOS.sys | `3eabcfe97e8a` | 3.2.0.0 | 2026-11-17T05:36:29Z | 9 | 1 | 0 | 129 |
| bdll | EasyAntiCheat_EOS.dll | `c4d06ee450c2` | — | 2026-11-17T13:34:50Z | 8 | 0 | 5 | 172 |
| adll | EasyAntiCheat.packed (1).dll | `28b0756d2be2` | — | 2026-11-17T13:40:14Z | 7 | 2 | 5 | 12638 |
| svc_exe | EasyAntiCheat_EOS.exe | `0bbe6d48f45f` | 1.5.9.0 | 2026-09-09T14:20:48Z | 7 | 9 | 0 | 1817 |
| setup_exe | EasyAntiCheat_EOS_Setup.exe | `b8f03456397d` | 1.5.3.0 | 2026-03-17T12:40:25Z | 6 | 9 | 0 | 1755 |
| eossdk | EOSSDK-Win64-Shipping.dll | `c65abd47aa78` | 1.19.4300.0 | 2026-09-28T23:06:45Z | 9 | 29 | 764 | 25616 |
| eossdk | EOSSDK-Win64-Shipping.dll | `7c3310271c39` | 1.20.4310.0 | 2026-10-23T18:25:17Z | 10 | 29 | 1086 | 30560 |
| stub | eac_usermode_167843594496242.dll | `052c169c1f73` | 1.0.0.0 | 2026-11-17T05:32:41Z | 5 | 0 | 0 | 16 |

### PDB GUID anchors

Captured for drift-attestation (pefile DIRECTORY_ENTRY_DEBUG):

| binary | PDB path | PDB GUID | age |
|---|---|---|---|
| driver | `Core.pdb` | `A02F44DB15F6D0624C4C44205044422E` | 1 |
| svc_exe | `EasyAntiCheat_EOS_Setup.pdb` | `709AA6EF801018104C4C44205044422E` | 1 |
| setup_exe | `EasyAntiCheat_EOS_Setup.pdb` | `01ED9DA59C2F4D6EBA9A3B1D0E5A3F60` | 1 |
| eossdk 1.19 | `EOSSDK-Win64-Shipping.pdb` | `D7995E495B474F9E8DEBB28D1EAAA2EB` | 1 |
| eossdk 1.20 | `EOSSDK-Win64-Shipping.pdb` | `1BF165FC56404B4BA9F5CCD7C7FB5E51` | 1 |

Driver + svc share the LLD-marker suffix `4C4C44205044422E` ("LLD PDB."
backfill) — consistent with `AI_STATE.md` line 16 which flags the driver
as LLD-linked.

### First real build-to-build drift found — EOSSDK 1.19 → 1.20

The only two-version family in the corpus. From
`diff/eossdk/imports_diff.md`:

| DLL | Added | Removed |
|---|---|---|
| CRYPT32.dll | — | `CryptMsgGetParam` |
| WINTRUST.dll | `WTHelperGetProvSignerFromChain`, `WTHelperProvDataFromStateData` | — |
| KERNEL32.dll | `CreateSemaphoreA`, `GetThreadGroupAffinity`, `InitOnceBeginInitialize`, `InitOnceComplete`, `InitializeConditionVariable`, `ReleaseSemaphore`, `SleepConditionVariableCS`, `WakeConditionVariable` | `IsDebuggerPresent`, `IsProcessorFeaturePresent`, `LocalAlloc`, `RtlCaptureContext`, `RtlLookupFunctionEntry`, `SetUnhandledExceptionFilter`, `TerminateProcess`, `UnhandledExceptionFilter` |
| MSVCP140.dll | `??_7?$basic_ostream@…@6B@` | 2× basic_ostream/basic_streambuf removed |
| VCRUNTIME140.dll | `__intrinsic_setjmp`, `longjmp` | — |
| api-ms-win-crt-heap-l1-1-0.dll | `_aligned_free`, `_aligned_malloc` | — |
| api-ms-win-crt-string-l1-1-0.dll | `strcpy`, `wcscmp`, `wcscpy` | — |

Interpretation (byte-grounded — these are IAT deltas, not inference):
- EOSSDK 1.20 shifted exception-handling off the `RtlCaptureContext` +
  `RtlLookupFunctionEntry` pair toward `setjmp` / `longjmp`. That is a
  **compiler-level** change, not an EAC-policy change.
- Signature verification moved from `CryptMsgGetParam` (CRYPT32 low
  level) to `WTHelper*` (WINTRUST high level) — same operation, higher
  abstraction.
- Threading added condition variables and OneTime-Init primitives (8
  new KERNEL32 imports) — new sync pattern in the SDK.

Export count jumped **764 → 1086** (+322 exports, +42%) between
2026-09-28 and 2026-10-23: the EOS SDK surface grew substantially in
~25 days.

Strings-diff pulled 5478 new ASCII strings. Signal highlights:

- `HandleLoginStatusChanged should transition Revoked->Inactive first`
- `InvalidAuth (deployment/token binding failure, not a lease loss).`
- `RenewalHttp401Plain (transient).`
- `RenewalHttp404 (last-wins).`
- `RenewalHttp409 (newer lease exists; last-wins).`
- `Vp9FrameBuffers are still referenced during ~LibvpxVp9Decoder.`
- `SupportedH264DecoderCodecs`

Interpretation: 1.20 added (a) a new auth-lease-renewal state machine
with explicit transient/404/409 handling, (b) VP9 + H264 video decoder
paths. Neither is EAC-core, but both affect the EOS SDK that EAC's
integration surface rides on.

### Setup vs svc drift — same PDB name, different builds

`EasyAntiCheat_EOS_Setup.pdb` is the compile-time PDB for **both**
`EasyAntiCheat_EOS_Setup.exe` (2026-03-17, 1.5.3.0, GUID `01ED9DA5…`)
and `EasyAntiCheat_EOS.exe` (2026-09-09, 1.5.9.0, GUID `709AA6EF…`).
Six months apart, two patch releases in between. The audit's `svc`
dossier covers only the 1.5.9 build; the 1.5.3 build sitting in
`C:\Program Files (x86)\EasyAntiCheat_EOS\` is prior-version
ground-truth for any future bisect work.

## What this does NOT prove

- No binary older than 2026-03-17 is accessible without external services.
- No pre-EOS ("legacy") EAC build was found on this machine
  (`AI_STATE.md` line 42 declared it out-of-scope, confirmed empirically).
- The `.eac` CDN payload is a VDL=0 placeholder on disk (per
  `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` line 39) — timeline capture
  requires the live-dump workflow at `tools/dumps/`, not this pipeline.

## Running the pipeline

```powershell
cd C:\Users\user\Downloads\eac\dynamic_capture
.\META3_run.ps1
```

With VT enrichment (optional, slow):
```powershell
$env:VT_API_KEY = "<your vt api key>"
python .\META3_collect_history.py
python .\META3_build_diff_matrix.py
```

Full prerequisites, OPSEC posture, output tree, and failure modes:
[`dynamic_capture/META3_README.md`](./dynamic_capture/META3_README.md).

## Artifacts

- Scripts: `dynamic_capture/META3_collect_history.py`,
  `dynamic_capture/META3_build_diff_matrix.py`,
  `dynamic_capture/META3_run.ps1`
- Companion README: `dynamic_capture/META3_README.md`
- Smoke-run corpus: `dynamic_capture/collected/` (8 PE files + 2 non-PE)
- Smoke-run diff tree: `dynamic_capture/diff/` (summary.md + 8 family
  subfolders)
- Manifest (every path found, source-tagged, redacted):
  `dynamic_capture/collected/collected_manifest.json`
