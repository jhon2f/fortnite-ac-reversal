# LIVE_STUB_ROTATION_SNAPSHOT

**Target:** rotating usermode stub `C:\Windows\System32\eac_usermode_<n>.dll`
**Mode:** READ-ONLY (Get-ChildItem + Get-FileHash only; no open-for-write, no memory read)
**Host clock:** America/New_York (UTC-05:00), 2026-12-05
**Pinned reference:** `C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll`
- size: **21432 bytes**
- sha256: `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`

**Process / service state captured during window:**
- Service `EasyAntiCheat_EOS`: **Stopped** (StartType=Manual)
- `EasyAntiCheat_EOS.exe`: not running
- `FortniteClient-Win64-Shipping*.exe`: not running
- Fortnite launcher: not running

---

## Snapshot 1 — 2026-12-05 T19:01:17.3498891-05:00

| # | filename | size | sha256 | ctime | mtime |
|---|---|---|---|---|---|
| 1 | `eac_usermode_167843594496242.dll` | 21432 | `052C169C...527112` | 2026-12-05T04:03:28.273 | 2026-12-05T04:03:28.273 |
| 2 | `eac_usermode_2969293106727.dll`   | 21432 | `052C169C...527112` | 2026-12-03T22:49:49.277 | 2026-12-03T22:49:49.277 |
| 3 | `eac_usermode_359545614811.dll`    | 21432 | `052C169C...527112` | 2026-12-04T14:06:52.540 | 2026-12-04T14:06:52.540 |
| 4 | `eac_usermode_458736112379.dll`    | 21432 | `052C169C...527112` | 2026-12-04T14:11:25.846 | 2026-12-04T14:11:25.846 |
| 5 | `eac_usermode_485212454814.dll`    | 21432 | `052C169C...527112` | 2026-12-05T04:17:44.671 | 2026-12-05T04:17:44.671 |
| 6 | `eac_usermode_487617582429.dll`    | 21432 | `052C169C...527112` | 2026-12-04T14:14:38.148 | 2026-12-04T14:14:38.148 |
| 7 | `eac_usermode_5382141413745.dll`   | 21432 | `052C169C...527112` | 2026-12-03T03:34:46.989 | 2026-12-03T03:34:46.989 |

Cardinality: 7. All sizes identical. All hashes identical. All hashes **match** pinned stub.

## Snapshot 2 — 2026-12-05 T19:02:21.5140083-05:00  (Δ = 64.164 s from Snap 1)

Identical file set, identical sizes, identical hashes, identical ctime/mtime values as Snapshot 1. No file added. No file removed. No file re-hashed differently.

## Snapshot 3 — 2026-12-05 T19:03:24.8124866-05:00  (Δ = 63.298 s from Snap 2, 127.462 s from Snap 1)

Identical file set, identical sizes, identical hashes, identical ctime/mtime values as Snapshots 1 and 2.

---

## Diff matrix (names only)

```
set(Snap1) == set(Snap2) == set(Snap3)
appeared  : {}
disappeared: {}
persisted : {167843594496242, 2969293106727, 359545614811,
             458736112379,   485212454814,   487617582429,
             5382141413745}
mtime_changes_within_window: 0
```

Every mtime/ctime pair is identical across the three captures — nothing was rewritten during the 127-second observation window, so this is not just "same names, new contents"; it is byte-identical state frozen on disk.

## Rotation-rate measurement

- Observation window: **127.462 s** wall-clock, 2026-12-05T19:01:17 → 2026-12-05T19:03:24 local.
- Birth events (new filename appearing with a fresh creation timestamp): **0**
- Death events (filename gone): **0**
- Rewrite events (same filename, new mtime): **0**
- Measured rotation rate during window: **0.000 events/s — quiescent.**

Historical ctime distribution (from the frozen set) shows that birth events do happen, but clustered around sessions:
- 2026-12-03 03:34 (one)
- 2026-12-03 22:49 (one)
- 2026-12-04 14:06–14:14 (three, inside ~8 minutes)
- 2026-12-05 04:03–04:17 (two, inside ~14 minutes)

Those clusters correspond to prior interactive sessions on this box (two distinct play/launch windows on 2026-12-04 and 2026-12-05 early-AM). Between those clusters the directory is quiescent — matching the current 127 s read.

## Reconciliation against cycle-1's "within-minutes rotation" claim

Cycle 1 recorded rotation **within minutes** of each other. That claim is **consistent with the ctime clusters above, NOT in conflict with this window's zero-rotation reading.** The rotation is driven by the EAC usermode service / launch pipeline, not by a free-running kernel timer, so with:

- `EasyAntiCheat_EOS` service = Stopped
- `EasyAntiCheat_EOS.exe` not running
- Fortnite not running
- No `FortniteClient-Win64-Shipping*` process

...there is no process present to allocate a new 13-digit random name, drop a stub, and leave it behind. Each cluster in the ctime table is a session fingerprint: EAC comes up, writes a fresh `eac_usermode_<13digit>.dll`, the service tears down, the file is left on disk uncollected, and the next session repeats. The garbage/stale copies accumulate until something (user cleanup, or EAC reinstall) removes them.

**Byte identity** across all seven persisted stubs **and** the pinned `binaries\eac_usermode_stub.dll` (`052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`, 21432 B) confirms the rotation surface is **name-only, not content-rotation**. The filename is a per-session nonce; the payload is a fixed loader stub. This matches what `30_usermode_module_layout.md` would predict for a bootstrap stub (`LoadLibraryExW` resolves the real heavy usermode module by handle from the service, so the on-disk bytes don't need to vary). [inferred as to which specific export performs the resolve; byte identity itself is verified.]

## Byte-identity re-confirm (normalized)

| artifact | size | sha256 |
|---|---|---|
| `C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll` (pinned) | 21432 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| all 7 live files @ Snap 1 | 21432 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| all 7 live files @ Snap 2 | 21432 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| all 7 live files @ Snap 3 | 21432 | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |

**All 22 hash computations agree.** Pinned == Live. The pinned copy in `binaries\` is a faithful byte snapshot of the currently-deployed EAC usermode bootstrap stub on this machine.

## Inputs (raw snapshot JSON preserved)

- `extract/live_stub_snap1.json`
- `extract/live_stub_snap2.json`
- `extract/live_stub_snap3.json`
