# Phase 2 — ETW XML analysis (G020 image-load + G021 stub-rotation) (2026-12-06 post-dump)

Partner workstream B findings. Inputs parsed this pass:

| File | Size | Harness |
|---|---:|---|
| `dynamic_capture/captures/eac_image_loads_20261206_181300.xml` | 603,232 B (17.8 MB ETL) | G020 image-load |
| `dynamic_capture/captures/stub_rotation_20261206_181317.xml` | 536,586 B (16 MB ETL) | G021 stub-rotation |

Parser: `dynamic_capture/captures/live_forensic_20261206_lead/etw_analysis/analyze_etw_xml.py`
(+ `g021_dir_coverage.py`); machine-readable output `etw_xml_analysis.json` beside it.
Evidence tiers: **[dyn]** = live capture bytes parsed here; **[inf]** = interpretation.

## (a) Total event count per provider **[dyn]**

**G020 — 391 events:**

| Provider | Events |
|---|---:|
| `Microsoft-Windows-Kernel-Process` (`{22FB2CD6-…-2FAD1FD0E716}`) | 389 |
| NT Kernel Logger (trace header/metadata) | 2 |

Kernel-Process EventID split: **5 = 195** (ImageLoad), **6 = 184** (ImageUnload),
**1 = 5** (ProcessStart), **2 = 5** (ProcessStop).

**G021 — 369 events:**

| Provider | Events |
|---|---:|
| `Microsoft-Windows-Kernel-File` (`{EDD08927-…-C2560FB5C289}`) | 367 |
| NT Kernel Logger (trace header/metadata) | 2 |

Kernel-File EventID split: **12 = 362** (Create-class — payload carries `Irp`,
`FileObject`, `IssuingThreadId`, `CreateOptions`, `CreateAttributes`,
`ShareAccess`, `FileName`), **30 = 1** (same create-class shape),
**10 = 2** + **11 = 2** (FileKey→FileName name-map events).

## (b) EAC/Fortnite-anchored events **[dyn]**

**Zero in both captures** — no image load, process start, or file create
references `eac_usermode_*`, `EasyAntiCheat*`, `FortniteClient*`,
`FortniteLauncher`, `FortniteBootstrapper`, or `EOSSDK`, and none carry
Execution PIDs 14808 / 11748 / 14076 / 12176.

The 5 process starts G020 did record are all the capture toolchain itself:
`logman.exe` (PID 34224), `wscript.exe` (34212) → child `cmd.exe` (7352),
plus two more starts in the same tooling family. No unexpected loads into
Fortnite/EAC PIDs.

This is the expected steady-state signature, not an instrumentation failure —
see (c).

## (c) G021 provider + keyword correctness **[dyn + inf]**

**Provider is correct.** `{EDD08927-9CC4-4E65-B970-C2560FB5C289}` is
Microsoft-Windows-Kernel-File, and the keyword mask `0x1490` demonstrably
delivered the Create event class with full `FileName` paths (362/367 events).

**Coverage of the stub directory is proven.** 29 create-class events touched
`\Device\HarddiskVolume3\WINDOWS\system32` (19 lowercase + 10 `System32`
casing) during the window — if an `eac_usermode_*.dll` had been created,
opened-for-write, or deleted there, G021's filter would have matched it.

**So why 0/369 matches?** Two compounding reasons:

1. **The window was seconds, not minutes.** Timestamps: G020 Start at
   18:13:00, G021 session started 18:13:17 — the maintainer pasted the whole block at
   once (the "idle 3-5 min" line was a pasted comment, not an elapsed
   interval). The effective capture window per harness was ~17 s or less.
2. **Rotation is launch-coupled.** The pre- and post-snapshots both show the
   same 8 stubs (`stub_pre_snap_20261206_181317.json` /
   `stub_post_snap_20261206_181317.json`, 8 files each). Lead's live finding
   earlier this session: the fresh stub `eac_usermode_407414994388837.dll`
   was written at 13:36:15 — **one second after** game spawn (13:36:14).
   No Fortnite/EAC process started during the window (corroborated by G020's
   5 tooling-only process starts and lead's separate 60-s ETW process-start
   capture showing zero EAC/Fortnite relaunches). A steady-state session
   does not rotate the stub.

Same verdict for **G020**: provider and keywords are correct (ImageLoad
EventID 5 carries `ImageName`/`ImageBase`/`ImageSize`/`ProcessID` — exactly
the fields docs 12/30 need); zero stub loads because no target process
started during the window.

## (d) Recommended fix **[inf]**

Harnesses need no code change. The capture **protocol** changes:

1. **Start both ETW sessions before launching Fortnite** (or relaunch
   Fortnite under capture). Pre-launch start catches the stub birth, the
   launcher's image loads into the game PID, and the svc handshake in one
   take. Commands stay identical; only ordering and patience change:
   `Start` → launch Fortnite → reach main menu → `Stop`.
2. **Honest windows.** G020 ≥ 3–5 min of *elapsed* wall time; G021 should
   span at least one full launch + menu + match-load. The pasted-comment
   mistake above is the failure mode to avoid.
3. **Optional keyword widening (G021):** only Create (12/30) and Name
   (10/11) classes arrived; if rotation ever deletes/renames old stubs
   rather than only writing new ones, add the provider's Delete and Rename
   keyword classes. Exact masks to be enumerated at capture time with
   `logman query providers Microsoft-Windows-Kernel-File` — do not hardcode
   masks from memory.

If a pre-launch capture still shows zero stub-birth events while a new
`eac_usermode_*.dll` appears in the post-snapshot, *then* the provider
theory is falsified and the fallback is a System32 directory watcher
(USN journal or ReadDirectoryChangesW on `C:\Windows\System32` for
`eac_usermode_*` creates).

## Impact on numbered docs (write-back targets after a successful pre-launch run)

- `30_usermode_module_layout.md` — stub delivery timing (launch + 1 s) →
  upgrade from static inference to `[dyn]` once the birth event is captured.
- `31_usermode_hooks.md` — stub rotation cadence (the original G021 gap).
- `12_kernel_callbacks.md` — which processes receive the stub (game /
  launcher / service / none-of-the-above).

Until then: the zero-match results are **negative evidence with proven
coverage** — they rule out steady-state rotation, they do not close the
cadence gap.

## Cross-reference

- `LIVE_SESSION_DYNAMIC_FORENSIC_SWEEP_20261206.md` — lead workstream A.
  Companion forensic sweep: non-admin + Tier A/B admin captures + dump
  analysis. Contains the byte-finding that this doc's §(c)-point-2 cites
  ("stub `eac_usermode_407414994388837.dll` written 13:36:15, one second
  after game spawn 13:36:14"), establishing the launch-coupled rotation
  model.
- `dynamic_capture/LIVE_SESSION_PHASE2.md` — Phase 2 command sheet.
  Amended 2026-12-06 post-integration to carry this doc's FINDING: G020
  and G021 Start blocks now run **before** Fortnite launches.
- `dynamic_capture/captures/live_forensic_20261206_lead/etw_analysis/analyze_etw_xml.py`
  + `g021_dir_coverage.py` — the parsers that produced the counts cited
  above; output JSON lives in the same directory.
- `_AUDIT_partner.md` §"Phase 2 — ETW XML analysis (G020 + G021)" — the
  audit subsection that cites this file.
