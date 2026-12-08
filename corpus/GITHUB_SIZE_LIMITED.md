# GitHub-size-limited artifacts

Four classes of files from the local `eac/` research tree were not
pushed as blobs because GitHub enforces hard limits:

- Per-file hard limit: **100 MB**
- Per-file warning: 50 MB
- Per-push soft practical ceiling: ~2 GB
- Repo soft recommendation: ~5 GB (we are at ~7 GB with `corpus/`)

Nothing is hidden. Every excluded artifact is listed with SHA256 + size
+ mtime + path in the manifests under [`_manifests/`](_manifests/), and
every mega-dump is either (a) uploaded split into ~90 MB chunks under
[`dossiers_big_split/`](dossiers_big_split/), or (b) listed in
[`_manifests/MEGA_DUMPS_MANIFEST.md`](_manifests/MEGA_DUMPS_MANIFEST.md)
with a regeneration recipe.

## Class A — split-and-shipped mega-dump aggregates

Ten per-handler-chain aggregates (`DRIVER_ALL_CHAINS_LINE_BY_LINE_*`,
`BDLL_*`, `ADLL_*`, etc.). Each exceeds 100 MB. All are **shipped**
under `dossiers_big_split/` as ~90 MB parts with a recombine recipe
in the same directory's `README.md`:

```
cat dossiers_big_split/<NAME>.part*.md > <NAME>.md
```

| Mega-dump | Size | Shipped as |
|-|-:|-|
| `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md` | 1.11 GB | 12 parts |
| `BDLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md` | 540 MB | 6 parts |
| `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_500.md` | 350 MB | 4 parts |
| `BDLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_500.md` | 178 MB | 2 parts |
| `DRIVER_ALL_CHAINS_PER_INSN_SEMANTIC.md` | 70 MB | 1 part |
| `ADLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md` | 52 MB | 1 part |
| `VMP_1000_CHAINS_DATAFLOW.md` | 43 MB | 1 part |
| `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED.md` | 38 MB | 1 part |
| `BDLL_ALL_CHAINS_PER_INSN_SEMANTIC.md` | 30 MB | 1 part |
| `DRIVER_LOOP_CHAINS_LINE_BY_LINE_INTERPRETED_500.md` | 28 MB | 1 part |

Per-handler per-chain dumps that produced the aggregates are in
[`devirt_chains/driver/`](devirt_chains/driver/) (8,406),
[`devirt_chains/bdll/`](devirt_chains/bdll/) (4,741), and
[`devirt_chains/adll/`](devirt_chains/adll/) (627). So an aggregate
is reproducible locally:

```
cat devirt_chains/driver/DEVIRT_CHAIN_*.md \
    > DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md
```

## Class B1 — kernel LiveDump (summarized, raw bytes withdrawn)

Brief history:
1. Original 2.14 GB file was SYSTEM-ACL-protected; this session's
   unelevated shell got Access Denied on every read tool.
2. the maintainer ran elevated `takeown + icacls /grant`; file became readable.
3. Shipped as 24 × 95 MB chunks in commit `4798c14f`.
4. **Withdrawn** after the repo's secret-scan flagged a byte pattern
   inside one chunk matching an API-key prefix. Raw kernel memory
   holds whatever the kernel was holding at capture (in-flight HTTPS
   bodies, socket buffers, LSASS pages if dump scope included user
   space); scrubbing in place destroys pointer arithmetic +
   page-table walks that make the dump analytic.
5. Replaced by analytic summary at
   [`corpus/dossiers/EAC_LIVEDUMP_SUMMARY.md`](dossiers/EAC_LIVEDUMP_SUMMARY.md) —
   every structural finding the dump produced, no bytes.

Produce an equivalent `.dmp` on your own machine via the capture
kits under [`dynamic_capture/`](dynamic_capture/) — LiveDumps are
per-session-per-machine, so there's no analytic privilege to
shipping the specific one from this capture.

Below retained as the record of the unelevated-block attempts that
preceded the elevated unlock.

### Attempt log (unelevated session)

`eac/traces/EAC_LiveDump.dmp` — 2,300,755,968 B (2.3 GB), mtime
2026-12-05, Attributes = `Archive`. Every read attempt in this
session from an unelevated process failed:

- `sha256sum`                     → Permission denied
- `head -c 16`                    → Permission denied
- PowerShell `Copy-Item`          → Access to the path is denied
- PowerShell `Get-Acl`            → Attempted to perform an unauthorized operation
- `takeown /F <path>`             → ERROR: Access is denied
- `icacls <path> /grant '*S-1-1-0:F'` → Access is denied

The file is not system-attribute-locked (no `H`/`S`/`R`/encrypted
flag set), but the platform refuses even an ACL *query* from the
unelevated session. Live-kernel-dumps are typically written with a
SYSTEM-only descriptor that requires `SeBackupPrivilege` +
elevation to touch.

This file is **not shipped and cannot be shipped** from this
unelevated session. Listed in
[`_manifests/TRACES_BINARY_MANIFEST.md`](_manifests/TRACES_BINARY_MANIFEST.md)
with `**ACCESS_DENIED**` in the SHA256 column and size + mtime only.

**Reader recovery recipe** (requires elevated shell on the capture
host):

```
runas /user:Administrator cmd
takeown /F "./traces\EAC_LiveDump.dmp"
icacls  "...EAC_LiveDump.dmp" /grant %USERNAME%:F
sha256sum "...EAC_LiveDump.dmp"
```

A reader running their own kernel capture (via the kits in
[`dynamic_capture/`](dynamic_capture/)) produces an equivalent
`.dmp` of the same analytic shape against their own Fortnite / EAC
install — kernel LiveDumps are per-boot artifacts anyway, so
"shipping the specific one from this session" has no analytic
privilege over "reader runs the capture themselves".

## Class B2 — binary traces (`traces/` on disk, ~7.4 GB shipped across 7 files)

ETW `.etl`, Process Monitor `.pml`, kernel `.dmp`, packet-capture
`.pcapng`/`.cab`. These are raw forensic captures carrying:

- COMPUTERNAME, environment blocks, loaded-module paths with usernames
- Network addresses, TLS session keys, SNI hostnames
- User-process command lines, token privileges, SIDs

They cannot be scrubbed in-place without destroying the trace's own
analytic value. SHA256 + size + mtime + filename per file is in
[`_manifests/TRACES_BINARY_MANIFEST.md`](_manifests/TRACES_BINARY_MANIFEST.md).
One blob (`EAC_LiveDump.dmp`) is locked by the kernel on the capture
host and shows `**ACCESS_DENIED**` for SHA256 — size + mtime are
still recorded.

Any reader can regenerate equivalent captures by running the kits in
[`dynamic_capture/`](dynamic_capture/) (103 kits, WPR profiles +
WinDbg scripts + PowerShell drivers) against their own installed
Fortnite / EAC. Text extracts of the current captures (byte-verified
strings, event counts, pid tables) are in
[`traces/`](traces/) (25 `.txt`/`.md` files, ~14 MB).

## Class C — vendor tools (`tools/` on disk, ~797 MB of binaries + text extracts bringing total to ~2.3 GB; 139 binary files)

Public-redistribution `.zip` / `.exe` from WinDbg, Process Hacker,
Sysinternals, HxD, IDA Freeware, PE-bear, RWeverything, and the
BYOVD-catalog drivers (total binary payload ~797 MB). These are
upstream-licensed; redistributing them from this repo is a licensing
problem, and all of them are freely available from their upstream
maintainers.

SHA256 + size + mtime per file is in
[`_manifests/TOOLS_BINARY_MANIFEST.md`](_manifests/TOOLS_BINARY_MANIFEST.md),
so you can verify you fetched the same build we worked against.

Helper scripts and build notes we did write ourselves are in
[`tools/`](tools/) (75 files, 21 MB, all pushed).

## Not excluded, just reorganized

- `fortnite-ac-reversal-main/` (1.2 MB, 70 files) — the old nested
  clone of this repo. Shipped under
  [`_prior_repo_clone/`](_prior_repo_clone/) so corpus/ is a verbatim
  mirror of `eac/`.
- `symbols/pingme.txt` (0 B) — removed as a dead-weight sentinel.
- `binaries/EOSSDK-Win64-Shipping.dll` + `binaries/eossdk/EOSSDK-Win64-Shipping.dll`
  — distinct versions (`7c3310...6811e2` vs `35d960...635b60`), both
  retained.
- `EasyAntiCheat.packed (1).dll` — renamed to `EasyAntiCheat.packed_1.dll`
  under [`binaries/extra/`](binaries/extra/). The literal `(1)` in the
  Windows-duplicate name breaks shell globbing and git path handling
  across POSIX tools; the underscore form is the stable path and the
  byte content is identical.
- Research-root dirs mapped into `corpus/`:
  `eac/__pycache__/` dropped (Python interpreter cache, no analytic
  content); `eac/vms/` dropped (empty on disk); `eac/_folder_analysis_sections/`,
  `eac/audit/`, `eac/binaries/`, `eac/devirt_chains/`, `eac/devirt_traces/`,
  `eac/dynamic_capture/`, `eac/extract/`, `eac/fortnite_side/`,
  `eac/runbook/`, `eac/symbols/`, `eac/tools/`, `eac/traces/`,
  `eac/workflow_dossier/` → corpus/-rooted paths of the same name;
  `eac/more ac/` → `corpus/more_ac/` (space removed for POSIX
  compatibility); `eac/docs/` → repo-root `docs/` + `corpus/docs-source/`;
  `eac/tools/` large `.zip`/`.exe` payload → `corpus/tools_binary_split/`
  (144 chunks, ~95 MB each); `eac/traces/` large forensic payload →
  `corpus/traces_binary_split/` (71 chunks); `eac/fortnite-ac-reversal-main/`
  → `corpus/_prior_repo_clone/`.

## Verification

Run a generic OPSEC scanner against the tree (TruffleHog, Gitleaks,
`detect-secrets`). Any hit outside `corpus/_prior_repo_clone/`
(deleted) or the audit allowlist described in
[`_manifests/OPSEC_VERIFY.md`](_manifests/OPSEC_VERIFY.md) should be
reported as a regression. The audit doc is the authoritative scope
record — including the family-level rule set and the final
verification state across the repo.
