# G021 — ETW stub-rotation cadence capture

Measures how often `C:\Windows\System32\eac_usermode_<rand>.dll` rotates
during a Fortnite session, which process creates each new copy, and
which process deletes the old ones. Closes master gap **G021** in the
2026-12-05 audit.

Background: `CLAUDE_NOTES.md` §Turn-11 recorded one in-session rotation
(`1038365159631.dll` → `485212454814.dll`, both SHA256 identical) but
provided no cadence data — birth rate, deletion rate, or the PID that
drives the churn.

---

## What the kit produces

| File (under `captures\`) | Contents |
|---|---|
| `stub_rotation_<stamp>.etl` | Raw ETW buffer, circular 512 MB cap. |
| `stub_rotation_<stamp>.xml` | tracerpt-decoded. Human-readable. |
| `stub_rotation_<stamp>.json` | Parser output — cadence stats + per-file timeline. |
| `stub_rotation_<stamp>.txt` | Same, as a flat summary. |
| `stub_pre_snap_<stamp>.json` | `Get-ChildItem` + SHA256 of every `eac_usermode_*.dll` at Start. |
| `stub_post_snap_<stamp>.json` | Same at Stop. |
| `eac_process_map_<stamp>.csv` | pid → image path snapshot at Start (lets us resolve PIDs that exited). |

Key numbers the parser emits in both JSON and TXT:

* **total_create_events / total_delete_events** — raw event counts filtered
  to `eac_usermode_*.dll`.
* **births_during_capture** — unique new filenames that didn't exist in the
  pre-snapshot.
* **birth_interval_seconds** — `count / min / max / mean / median / stdev`
  of the gaps between consecutive births. This is the cadence number.
* **per_file[].creators** / **per_file[].deleters** — `{pid (image.exe): hits}`
  so you can see whether `services.exe`, `EasyAntiCheat_EOS.exe`, the driver
  (`System` ≡ pid 4), or the game itself is cycling the file.
* **content_hashes_seen** — all distinct SHA256 values across pre + post.
  More than one hash ⇒ content rotation. One hash ⇒ filename-only churn
  (consistent with the Turn-11 finding).

---

## Prerequisites

| Requirement | Why |
|---|---|
| **Elevated shell (Administrator)** | Microsoft-Windows-Kernel-File is a kernel-scope ETW provider; non-admin can't enable it. |
| **Fortnite installed + EAC service present** | We want to observe rotation while the anti-cheat runtime is actually alive. The driver demand-starts on game launch (`AI_STATE.md`). |
| **Python 3.x on PATH** | Parser is stdlib-only, no pip. Verified against 3.11. |
| **logman.exe + tracerpt.exe** | Both are Windows-native (`C:\Windows\System32`). No downloads. |
| **~2 GB free on C:** | Circular ETL is 512 MB, XML decode ≈ 2–4× that. |

No third-party downloads. No binaries to hash-verify. Everything is
`System32`-native.

---

## How to run

### Fastest path (cmd.exe elevated)

```cmd
cd C:\Users\user\Downloads\eac\dynamic_capture
G021_run.bat start

:: ---- launch Fortnite, play / idle for 15-60 minutes ----

G021_run.bat stop
```

Reports land in `C:\Users\user\Downloads\eac\dynamic_capture\captures\`.

### PowerShell path (equivalent)

```powershell
cd C:\Users\user\Downloads\eac\dynamic_capture
.\G021_capture_stub_rotation.ps1 -Action Start
# ... play ...
.\G021_capture_stub_rotation.ps1 -Action Stop
```

Status check (session alive?):

```powershell
.\G021_capture_stub_rotation.ps1 -Action Status
```

### Timing

* **Minimum useful window:** ~15 min with the game launched at least once,
  so you catch at least one rotation.
* **Recommended:** 60 min covering one full matchmaking cycle (launcher
  spin-up + in-match + post-match tear-down). This is where stale copies
  get reaped.
* **Overnight:** session also survives lid-close / sleep (ETW drops
  events only during S4). Circular buffer caps disk at 512 MB.

Stop time is dominated by `tracerpt`: ~1 min per 100 MB of ETL on a
modern NVMe. The Python parser is streaming — negligible RAM, ~10 s per
GB of XML.

---

## What phase of the EAC lifecycle to run against

The driver `EasyAntiCheat_EOS.sys` is demand-start — it only loads when
Fortnite launches. The user-mode service `EasyAntiCheat_EOS.exe` runs
under `services.exe` and spins at launcher start.

Three phases worth capturing separately (restart capture between each
to isolate):

1. **Pre-launch (service alive, driver absent).** Start capture, DO NOT
   launch Fortnite. Idle 15 min. Confirms whether the service alone
   churns the stub.
2. **Full session.** Start capture, launch Fortnite, play a match, exit.
   Stop. This is the primary dataset for the audit.
3. **Driver-only reload.** Game exit leaves driver resident briefly; stop
   capture after driver unload (watch `fltmc filters | findstr
   EasyAntiCheat_EOSSys` disappear).

---

## Reversal / cleanup

The capture is **non-destructive**. Specifically:

| Side effect | Reversal |
|---|---|
| `logman` ETW session `EAC_G021_StubRotation` lives until Stop. | `G021_run.bat stop` removes it. Orphan check in Start also kills any stale session before creating a new one. |
| `captures\*.etl` / `.xml` / `.json` / `.txt` | Delete the folder when you're done. Nothing writes outside `dynamic_capture\captures\`. |
| No registry keys, no services, no filesystem hooks installed. | — |

If the shell dies mid-capture, `logman stop EAC_G021_StubRotation -ets`
cleans up the orphan session.

---

## Security notes

* Scripts write **only** inside `C:\Users\user\Downloads\eac\dynamic_capture\`.
  No network calls. No phone-home.
* The parser pulls a live `tasklist` to resolve PIDs that exited between
  capture and Stop. `tasklist` output stays local; no name is uploaded.
* The pre/post snapshots include SHA256 of each stub DLL so the Turn-11
  "content-identical rotation" claim can be regression-checked across
  captures.

---

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `Must run elevated` on Start | Open an admin PowerShell / cmd. ETW kernel providers refuse user tokens. |
| `logman create trace ... Error: 0x800700B7` | Duplicate session name. Run Stop first or pass `-SessionName <new>`. |
| Empty `events_matched_stub` in report | Driver was never loaded during the window. Confirm `fltmc filters | findstr EasyAntiCheat_EOSSys` returned a row at least once mid-capture. |
| `tracerpt` returns `0x800F1000` | Corrupt / truncated ETL — happens if Stop races a system shutdown. Restart capture. |
| `ParserScript not found` | You renamed `G021_parse_stub_rotation.py`. Pass `-ParserScript <path>` to Stop. |

---

## Expected output shape (JSON, abridged)

```json
{
  "generated_utc": "2026-12-05T21:30:05+00:00",
  "pre_snapshot_count": 7,
  "post_snapshot_count": 6,
  "cadence": {
    "total_events_in_xml": 148321,
    "events_matched_stub": 17,
    "unique_names_seen": 3,
    "births_during_capture": 1,
    "total_create_events": 11,
    "total_delete_events": 2,
    "birth_interval_seconds": {
      "count": 0, "min": null, "max": null,
      "mean": null, "median": null, "stdev": null
    }
  },
  "diff": {
    "vanished_during_capture": ["eac_usermode_359545614811.dll"],
    "born_during_capture":     ["eac_usermode_908172334651.dll"],
    "survived_both":           ["eac_usermode_167843594496242.dll", "..."]
  },
  "content_hashes_seen": ["052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112"],
  "content_rotation": false,
  "per_file": {
    "eac_usermode_908172334651.dll": {
      "first_create":  "2026-12-05T21:12:47+00:00",
      "create_count":  3,
      "delete_count":  0,
      "creators":      {"868 (services.exe)": 2, "4 (System)": 1},
      "deleters":      {},
      "dispositions":  {"CREATE": 1, "OPEN": 2},
      "is_post":       true
    }
  }
}
```

The `creators` dict is the headline: the PID that first creates a never-
before-seen stub name is the component driving rotation. In the Turn-11
hypothesis, this should be either `services.exe` (hosting the EAC
service) or `System` (pid 4, if the driver itself issues an `IoCreateFile`
from kernel). The capture settles the question.

---

## Follow-up gaps this feeds

* **G021** — closed by this capture (cadence stats + creator PID).
* **G031** — if `creators` shows a kernel PID (pid 4 = System), that
  connects to driver function `0x1D48EE` (IRP_MJ_CREATE) and the next
  question is which driver subroutine issues the create. Static grep for
  `IoCreateFile` callers in the devirted chain.
* **G019** — per-IOCTL caller validation. The creator PID also tells us
  whether the stub is manufactured in response to a specific IOCTL from
  user-mode or purely by driver-side scheduling.
