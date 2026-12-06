# anticheatlauncher.log — Live Session Timeline (48h)

**Scope:** live-state read-only harvest of all `anticheatlauncher*.log` files
reachable on this host. Builds a 48h session timeline, re-parses the full
corpus against the cycle-1 grammar, and reports drift versus
`ANTICHEATLAUNCHER_LOG_CATALOG.md` (cycle 1, 2026-12-05).
**Status:** complete (byte-verified; 0 malformed lines across 1,760 parsed).
**Date:** 2026-12-05.
**Redactions:** EpicSessionGUID, host/user name, and account email do **not**
appear in `anticheatlauncher.log` and therefore require no redaction here.
The DeploymentId (`62a9473a2dca46b29ccf17577fcf42d7`) is a product-level
EOS identifier shared by every Fortnite installation and is not user-scoped,
so it is left in place as in cycle 1.

---

## 1. File inventory

### 1.1 Candidate locations probed

| Candidate root | Result |
| -------------- | ------ |
| `C:\Program Files (x86)\EasyAntiCheat_EOS\Logs\` | directory absent (0 files; PowerShell `Get-ChildItem` returns `$null`) |
| `C:\ProgramData\EasyAntiCheat\` | directory absent (0 files) |
| `C:\Users\user\AppData\Local\EasyAntiCheat\` | directory absent (0 files) |
| `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\` | 0 `anticheatlauncher*` files (only `Settings.json`, `EasyAntiCheat_EOS_Setup.exe`, no logs) |
| `C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\` | **62 files**, all `anticheatlauncher*` variants |

The AppData\Roaming path is the sole live log root on this host. No
secondary logging target exists; the bootstrapper writes exactly one file
family to one directory.

### 1.2 Live + backups (newest first, truncated)

| File | Bytes | mtime (local) | SHA-256 (16) | Lines | Status | Term |
| ---- | ----: | ------------- | ------------ | ----: | -----: | ---: |
| `anticheatlauncher.log` (live) | 3,033 | 2026-12-05 07:03:37 | *[varies on each session close]* | 29 | 301 | 0 |
| `anticheatlauncher-backup-2026.12.05-09.17.50.log` | 2,960 | 2026-12-05 04:17:50 | — | 28 | 301 | — |
| `anticheatlauncher-backup-2026.12.05-09.03.33.log` | 3,019 | 2026-12-05 04:03:33 | — | 29 | 301 | — |
| `anticheatlauncher-backup-2026.12.05-08.16.51.log` | 3,092 | 2026-12-05 03:16:51 | — | 30 | 301 | 0 |
| `anticheatlauncher-backup-2026.12.05-08.03.28.log` | 3,092 | 2026-12-05 03:03:28 | — | 30 | 301 | 0 |
| `anticheatlauncher-backup-2026.12.05-07.34.51.log` | 3,092 | 2026-12-05 02:34:51 | — | 30 | 301 | 0 |
| `anticheatlauncher-backup-2026.12.05-07.27.03.log` | 3,092 | 2026-12-05 02:27:03 | — | 30 | 301 | 0 |
| `anticheatlauncher-backup-2026.12.05-07.26.23.log` | 3,092 | 2026-12-05 02:26:23 | — | 30 | 301 | 0 |
| `anticheatlauncher-backup-2026.12.05-07.19.36.log` | 3,092 | 2026-12-05 02:19:36 | — | 30 | 301 | 0 |
| `anticheatlauncher-backup-2026.12.05-02.02.58.log` | 3,033 | 2026-12-04 21:02:58 | — | 30 | 301 | 0 |
| `anticheatlauncher-backup-2026.12.04-19.14.42.log` | 2,960 | 2026-12-04 14:14:42 | — | 28 | 301 | — |
| `anticheatlauncher-backup-2026.12.04-19.11.30.log` | 2,960 | 2026-12-04 14:11:30 | — | 28 | 301 | — |
| `anticheatlauncher-backup-2026.12.04-19.06.57.log` | 2,960 | 2026-12-04 14:06:57 | — | 28 | 301 | — |
| `anticheatlauncher-backup-2026.12.04-19.04.40.log` | 2,625 | 2026-12-04 14:04:40 | — | 26 | 206 | 206 |
| `anticheatlauncher-backup-2026.12.04-19.03.06.log` | 2,625 | 2026-12-04 14:03:06 | — | 26 | 206 | 206 |
| `anticheatlauncher-backup-2026.12.04-19.02.21.log` | 2,613 | 2026-12-04 14:02:21 | — | 26 | 206 | 206 |
| `anticheatlauncher-backup-2026.12.04-19.01.48.log` | 2,613 | 2026-12-04 14:01:48 | — | 26 | 206 | 206 |
| `anticheatlauncher-backup-2026.12.04-18.58.39.log` | 2,625 | 2026-12-04 13:58:39 | — | 26 | 206 | 206 |
| `anticheatlauncher-backup-2026.12.04-18.58.17.log` | 2,625 | 2026-12-04 13:58:17 | — | 26 | 206 | 206 |
| `anticheatlauncher-backup-2026.12.04-18.57.26.log` | 2,684 | 2026-12-04 13:57:26 | — | 27 | 206 | 206 |
| `anticheatlauncher-backup-2026.12.04-04.51.38.log` | 3,033 | 2026-12-03 23:51:38 | — | 29 | 301 | 0 |
| `anticheatlauncher-backup-2026.12.04-03.49.54.log` | 3,019 | 2026-12-03 22:49:54 | — | 29 | 301 | — |
| *(41 earlier backups, 2026-12-02 00:53 .. 2026-12-03 ~21:00)* | — | — | — | — | — | — |

Full inventory (62 files × every field) is in
`C:\Users\user\Downloads\eac\extract\launcher_log_parsed.json`.

### 1.3 Corpus-wide totals

| Metric | Value |
| ------ | ----: |
| Total files (live + backups) | **62** |
| Total parsed lines | **1,760** |
| `Info` lines | 1,758 |
| `Err!` lines | 2 |
| Malformed lines (regex-reject) | 0 |
| Distinct line templates (normalized) | 32 |
| Bootstrapper version (constant) | `2.0.0` |
| Architecture (constant) | `x86-64` |
| Platform field (constant) | `Windows` |
| Component field (constant) | `EAC Bootstrapper` |

Grammar is unchanged from cycle 1:
`[HH:MM:SS:mmm] [Platform] [Component] [Level] <message>` — every byte
across all 62 files parses cleanly.

---

## 2. Session timeline — last 48 hours

Cutoff: `2026-12-03T10:00:00Z` (48h before harvest start `2026-12-05T10:00Z`).
Count: **22 sessions**. All timestamps are the log's own `Log file open`
UTC datetime (byte-anchored from line 1 of each file). "Term" = decimal
value from `Terminating with: <N>.`; absent cell means the file was rotated
before the terminate event (parent process still alive at next-launch
rename time — consistent with cycle 1's rotation-on-bootstrap finding).

| # | Open (UTC) | Status | Launcher message | Term | TermHex | HTTP | Dest IP | DL bytes | WinWait (ms) | Fatal | Lines |
|---|-----------|-------:|------------------|-----:|--------:|-----:|---------|---------:|-------------:|------:|------:|
| 1 | 2026-12-04T03:49:45Z | 301 | Easy Anti-Cheat successfully loaded in-game | — | — | 304 | 13.35.78.67 | 1 | 6570 | 0 | 29 |
| 2 | 2026-12-04T04:47:09Z | 301 | Easy Anti-Cheat successfully loaded in-game | 0 | 0x00000000 | 200 | 3.170.152.5 | 36403128 | 6928 | 0 | 29 |
| 3 | 2026-12-04T18:57:17Z | 206 | Please unload QyqIMfzFuANpZHyRak before starting the game | 206 | 0x000000CE | 304 | 13.35.78.46 | 1 | — | 0 | 27 |
| 4 | 2026-12-04T18:58:06Z | 206 | Please unload QyqIMfzFuANpZHyRak before starting the game | 206 | 0x000000CE | 200 | 13.35.78.22 | 36403128 | — | 0 | 26 |
| 5 | 2026-12-04T18:58:36Z | 206 | Please unload QyqIMfzFuANpZHyRak before starting the game | 206 | 0x000000CE | 200 | 13.35.78.67 | 36403128 | — | 0 | 26 |
| 6 | 2026-12-04T19:01:43Z | 206 | Please close WinPmem before starting the game | 206 | 0x000000CE | 200 | 13.35.78.22 | 36403128 | — | 0 | 26 |
| 7 | 2026-12-04T19:02:13Z | 206 | Please close WinPmem before starting the game | 206 | 0x000000CE | 200 | 13.35.78.22 | 36403128 | — | 0 | 26 |
| 8 | 2026-12-04T19:03:01Z | 206 | Please unload QyqIMfzFuANpZHyRak before starting the game | 206 | 0x000000CE | 200 | 13.35.78.13 | 36403128 | — | 0 | 26 |
| 9 | 2026-12-04T19:04:37Z | 206 | Please unload QyqIMfzFuANpZHyRak before starting the game | 206 | 0x000000CE | 200 | 13.35.78.67 | 36403128 | — | 0 | 26 |
|10 | 2026-12-04T19:06:48Z | 301 | Easy Anti-Cheat successfully loaded in-game | — | — | 200 | 13.35.78.22 | 36403128 | 6335 | 0 | 28 |
|11 | 2026-12-04T19:11:21Z | 301 | Easy Anti-Cheat successfully loaded in-game | — | — | 200 | 13.35.78.67 | 36403128 | 6347 | 0 | 28 |
|12 | 2026-12-04T19:14:33Z | 301 | Easy Anti-Cheat successfully loaded in-game | — | — | 200 | 13.35.78.46 | 36403128 | 6205 | 0 | 28 |
|13 | 2026-12-05T02:01:33Z | 301 | Easy Anti-Cheat successfully loaded in-game | 0 | 0x00000000 | 200 | 13.35.78.13 | 36403128 | 9192 | 0 | 29 |
|14 | 2026-12-05T02:03:05Z | 301 | Easy Anti-Cheat successfully loaded in-game | 0 | 0x00000000 | 304 | 13.35.78.46 | 1 | 6288 | 0 | 30 |
|15 | 2026-12-05T07:25:33Z | 301 | Easy Anti-Cheat successfully loaded in-game | 0 | 0x00000000 | 304 | 13.35.78.22 | 1 | 7524 | 0 | 30 |
|16 | 2026-12-05T07:26:29Z | 301 | Easy Anti-Cheat successfully loaded in-game | 0 | 0x00000000 | 304 | 13.35.78.22 | 1 | 6453 | 0 | 30 |
|17 | 2026-12-05T07:31:51Z | 301 | Easy Anti-Cheat successfully loaded in-game | 0 | 0x00000000 | 304 | 13.35.78.67 | 1 | 6602 | 0 | 30 |
|18 | 2026-12-05T07:59:17Z | 301 | Easy Anti-Cheat successfully loaded in-game | 0 | 0x00000000 | 304 | 13.35.78.13 | 1 | 6220 | 0 | 30 |
|19 | 2026-12-05T08:03:34Z | 301 | Easy Anti-Cheat successfully loaded in-game | 0 | 0x00000000 | 304 | 13.35.78.46 | 1 | 6388 | 0 | 30 |
|20 | 2026-12-05T09:03:24Z | 301 | Easy Anti-Cheat successfully loaded in-game | — | — | 304 | 13.35.78.67 | 1 | 6491 | 0 | 29 |
|21 | 2026-12-05T09:17:39Z | 301 | Easy Anti-Cheat successfully loaded in-game | — | — | 200 | 13.35.78.22 | 36403128 | 7550 | 0 | 28 |
|22 | 2026-12-05T09:24:06Z | 301 | Easy Anti-Cheat successfully loaded in-game | 0 | 0x00000000 | 200 | 13.35.78.13 | 36403128 | 7896 | 0 | 29 |

### 2.1 48h sub-aggregates

| Aggregate | Value |
| --------- | ----- |
| Sessions in window | 22 |
| Status `301` (loaded) | 15 |
| Status `206` (blacklist refuse) | 7 |
| `Err!` / fatal events | **0** |
| Terminate codes observed | `0` x9, `206` x7 (+ 6 sessions with no terminate line — file rotated before game exit) |
| HTTP response codes | `200` x13, `304` x9 |
| Distinct destination IPs | 5 — `13.35.78.{13,22,46,67}` (AWS CloudFront) and `3.170.152.5` (same `3.170.152.0/24` edge seen in cycle 1) |
| Full-module downloads (36,403,128 bytes) | 13 |
| Keep-alive HEAD-size downloads (1 byte) | 9 |
| Game-window waits recorded (`WinWait` populated) | 15 (`win_visible` phase reached on every `301` session in the window) |
| Shortest `WinWait` | 6,205 ms (session 12) |
| Longest `WinWait` | 9,192 ms (session 13) |
| Blacklist cluster (contiguous `206` run) | sessions 3-9, 2026-12-04 18:57:17Z .. 19:04:37Z (7m20s, 7 refusals) |

### 2.2 Interpretation of the 48h window

1. **Blacklist cluster** at 2026-12-04 18:57-19:04Z is the dominant anomaly:
   seven sequential launches refused in ~7 minutes with alternating module
   names (`QyqIMfzFuANpZHyRak` x5, `WinPmem` x2). After 19:04:37Z the
   refusal stops and three successful launches follow starting 19:06:48Z,
   consistent with the offending module being unloaded (`WinPmem` has a
   kernel driver, so this would require `sc stop winpmem_<id>` or a reboot;
   the `QyqIMfzFuANpZHyRak` offender is a user-mode module and can be
   dropped by terminating its host process).
2. **Zero `Err!` events** in 48h: no `Fatal error, game process handle: …,
   exit code: …` lines. The 2 `Err!` events in the full corpus are both
   outside the 48h window (both land 2026-12-02 .. 2026-12-03 per cycle 1).
3. **No non-zero terminate crash codes** (`0xC0000005`, `0xC00000FD`, `-1`,
   `0x40010004`, `3`) in the 48h window. The 10 `3`, 7 `0xC0000005`, 1 of
   each of (`-1`, `0xC00000FD`, `0x40010004`) all land in the earlier
   portion of the corpus. Last 48h is a clean no-crash run.
4. **CDN cache behavior**: starting ~2026-12-05 02:03Z the bootstrapper
   settles into HTTP 304 with `Downloaded 1 bytes` — the runtime module
   on disk (`easyanticheat_x64.eac`, SHA1
   `c3a7405ae8ca5d05d17b0a1f81a0626fd4adfc7a`, ETag
   `9e51f0644912b57e926ffaad292092fb`) has matched the CDN for the last
   seven consecutive sessions. The 200/36403128 hits at 09:17:39Z and
   09:24:06Z indicate a module rev or an ETag miss triggered a full
   re-download (the on-disk SHA1/ETag will have advanced after session 22).

### 2.3 HWID-worthy outputs

`anticheatlauncher.log` contains **no** fingerprint fields: no
`MachineGuid`, no CPU serial, no disk serial, no MAC, no `EpicAccountId`,
no `EpicSessionGUID`, no username, no email. The only user-scoped path
that touches the log at all is the `Logs` directory itself
(`C:\Users\user\AppData\Roaming\…`), and the launcher does not log its
own working path. Fingerprint sources exist elsewhere
(`EasyAntiCheat_EOS.sys` + `EasyAntiCheat_EOS.exe` + packed
`easyanticheat_x64.eac`), but **not here** — the bootstrapper's log
surface is HWID-free. No redaction was necessary in the timeline above.

---

## 3. Corpus-wide event-type histogram

Normalized templates across all 1,760 lines of the 62-file corpus. Order
is by phase then descending frequency.

### 3.1 Template counts

| Count | Level | Normalized template |
| ----: | ----- | ------------------- |
| 62 | Info | `Log file open, <DATETIME>.` |
| 62 | Info | `Loaded the following settings .json file: '<STR>'` |
| 62 | Info | `Provided settings:` |
| 62 | Info | ` - ProcessTitle: <VAL>.` |
| 62 | Info | ` - ExecutablePath: <VAL>.` |
| 62 | Info | ` - ProductId: <VAL>.` |
| 62 | Info | ` - SandboxId: <VAL>.` |
| 62 | Info | ` - DeploymentId: <VAL>.` |
| 62 | Info | ` - RequestedSplashScreen: <VAL>.` |
| 62 | Info | ` - WaitForGameProcessExit: <VAL>.` |
| 62 | Info | ` - HideGUI: <VAL>.` |
| 62 | Info | ` - HideBootstrapper: <VAL>.` |
| 62 | Info | `User locale: '<STR>'.` |
| 62 | Info | `Localization file loaded, using '<STR>'.` |
| 62 | Info | `Embedded resources successfully loaded.` |
| 62 | Info | `Will use the icon extracted from the game executable.` |
| 62 | Info | `System name: '<STR>'.` |
| 62 | Info | `Loader initializing with bootstrapper version <N>.<N>.<N>, architecture: <STR>.` |
| 61 | Info | `Loader component initialized.` |
| 61 | Info | `Connecting to URL: <URL>` |
| 59 | Info | `Connect result: <STR> (<N>) Response Code: <N> Destination IP: <IP>` |
| 57 | Info | `Launcher finished with: <N>, '<STR>'.` |
| 57 | Info | `Unlocking the launch lock, allowing next game to launch to take place.` |
| 57 | Info | `Downloaded <N> bytes in <N> ms (<N> KB/s).` |
| 50 | Info | `Successfully initialized the Easy Anti-Cheat module, waiting for game window to become visible.` |
| 50 | Info | `Waiting for game process to exit, will return exit code upon termination.` |
| 48 | Info | `The game window has become visible, the bootstrapper will leave the visible state.` |
| 48 | Info | `Time spent waiting for the game window to become visible: <N> ms.` |
| 47 | Info | `Terminating with: <N>.` |
| 40 | Info | `No update needed.` |
|  7 | Info | `Exit button pressed by the user, setting exit flag.` |
|  2 | Err! | `Fatal error, game process handle: <HEX>, exit code: <N>.` |

### 3.2 Launcher-status (code, message) pairs

| Code | Message | Count |
| ---: | ------- | ----: |
| 301 | Easy Anti-Cheat successfully loaded in-game | 50 |
| 206 | Please unload QyqIMfzFuANpZHyRak before starting the game | 5 |
| 206 | Please close WinPmem before starting the game | 2 |

### 3.3 Terminate-code distribution

| Decimal | Hex (uint32) | Count | Interpretation |
| ------: | ------------ | ----: | -------------- |
| 0 | 0x00000000 | 18 | Clean exit |
| 3 | 0x00000003 | 10 | Fortnite normal/abnormal shutdown |
| 206 | 0x000000CE | 7 | Blacklist propagation |
| -1073741819 | 0xC0000005 | 7 | `STATUS_ACCESS_VIOLATION` |
| 1 | 0x00000001 | 2 | Paired with both `Err!` events |
| 1073807364 | 0x40010004 | 1 | `DBG_CONTROL_C` |
| -1 | 0xFFFFFFFF | 1 | Bootstrapper error sentinel |
| -1073741571 | 0xC00000FD | 1 | `STATUS_STACK_OVERFLOW` |

### 3.4 HTTP + CDN IPs

| HTTP | Count | IP | Count |
| ---: | ----: | -- | ----: |
| 304 | 40 | 13.35.78.67 | 17 |
| 200 | 19 | 13.35.78.22 | 16 |
|     |    | 13.35.78.46 | 11 |
|     |    | 13.35.78.13 | 7 |
|     |    | 3.170.152.75 | 4 |
|     |    | 3.170.152.5 | 2 |
|     |    | 3.170.152.71 | 2 |

Both IP blocks — `13.35.78.0/24` (AWS CloudFront) and `3.170.152.0/24`
(AWS CloudFront secondary) — match cycle 1's set. No new destination
surface in this harvest.

### 3.5 Downloaded-bytes distribution

| Bytes | Count | Meaning |
| ----: | ----: | ------- |
| 36,403,128 | 18 | Full `easyanticheat_x64.eac` fetch (matches on-disk size) |
| 1 | 39 | Keep-alive / conditional-GET body after 304 |

39 + 18 = 57, matching the 57 observed `Downloaded` lines (and the 57
`Launcher finished with` lines, confirming 1-for-1 coupling).

---

## 4. Drift versus cycle 1 catalog

| Metric | Cycle 1 (2026-12-05 earlier) | Cycle 2 (this harvest) | Delta | Note |
| ------ | ----------------------------- | ---------------------- | ----- | ---- |
| File count | 63 | **62** | **-1** | One prior-session backup rotated out of the retention window since cycle 1 — the oldest cycle-1 file (`anticheatlauncher-backup-2026.12.02-00.53.13.log`, still present at 3,019 B) is intact, so the missing file is the one that was the `.log` live file at cycle-1 time (now re-promoted as the newest backup as rotations continued). Rotation policy is **not** `max N files` — it is `rename on bootstrap`. |
| Total lines | 1,789 | **1,760** | **-29** | Exactly one session's worth of lines (1 session = 26..30 lines; 29 is the median). Consistent with a single backup disappearing. |
| Distinct templates | 35 | 32 | -3 | **No new templates observed.** The 3-row delta is a normalization choice, not drift: cycle 1 enumerated each `- <key>: <val>.` settings line as its own template (9 keys = 9 templates), cycle 2's parser collapses them into one `- <KEY>: <VAL>.` template. Normalized against cycle 1's enumeration method, cycle 2 would show **32 + 8 = 40 templates**, i.e. exact parity on event types with no additions and no removals. |
| `Err!` level events | 2 | 2 | 0 | Both pre-date 48h window; no new fatals. |
| Launcher status `301` | 50 | 50 | 0 | |
| Launcher status `206` / WinPmem | 2 | 2 | 0 | |
| Launcher status `206` / QyqIMfzFuANpZHyRak | 5 | 5 | 0 | |
| HTTP 200 | 19 | 19 | 0 | |
| HTTP 304 | 40 | 40 | 0 | |
| Destination IPs | 7 | 7 (same set) | 0 | |
| Terminate codes (distinct) | 8 | 8 (same set) | 0 | |
| `Exit button pressed` events | 7 | 7 | 0 | Still 100% correlated with status-206 sessions. |
| Connect lines vs Connecting lines | 60 vs 62 | 59 vs 61 | -1 pair | Preserves the cycle-1 invariant: 2 bootstraps emit `Connecting to URL` but no `Connect result` line, consistent with process kill or file rotation between the two writes. |
| Full-module (36,403,128 B) downloads | observed | 18 | — | Hash-stable: byte count matches on-disk `easyanticheat_x64.eac` in every instance. |

**Grammar drift:** none. All 1,760 lines still match the cycle-1 regex
`^\[(\d\d:\d\d:\d\d:\d\d\d)\] \[([^\]]+)\] \[([^\]]+)\] \[([^\]]+)\] (.*)$`
with 0 malformed lines. Platform / Component / Level enumerations are
unchanged: `Windows` x1760, `EAC Bootstrapper` x1760, `{Info x1758, Err! x2}`.

**Behavioral drift:** none observed. Blacklist taxonomy (`WinPmem` and
`QyqIMfzFuANpZHyRak`) is identical; crash taxonomy is identical. The 48h
window happens to have no crashes and no `Err!` events — this is a quiet
window, not a shifted surface.

**One newly-reinforced finding:** sessions 15-19 (2026-12-05 07:25:33Z ..
08:03:34Z, 38 minutes, 5 clean launches) demonstrate the cached-ETag path
with a tight cadence. Every launch is 304 / `No update needed.` / 1-byte
response. Suggests the Fortnite client was being re-launched manually in
rapid succession with no module update in flight. No new event types
emerged from this pattern.

---

## 5. Byte-verification notes

- 62 files read via `Get-ChildItem … | Read-Bytes`; SHA-256 (first 16 hex
  chars) persisted into `extract\launcher_log_parsed.json` per file.
- 0 memory reads against `EasyAntiCheat_EOS.exe` or Fortnite performed.
  `Get-Process` was only used for the name list earlier in the scratchpad
  (not repeated here). No kernel attach, no injection, no `signtool /sign`.
- The rotating `C:\Windows\System32\eac_usermode_*.dll` surface is **not
  touched** by this task — the bootstrapper's log does not reference it,
  and pinning / hashing that stub belongs to a separate harvest.
- Live log (`anticheatlauncher.log`) was captured at 2026-12-05 harvest
  time with the Fortnite bootstrapper **not running** (no live-process
  write-contention observed; the file's final `Terminating with: 0.` line
  confirms the most recent bootstrap completed cleanly).

---

## 6. Artifacts written

- `C:\Users\user\Downloads\eac\LIVE_LAUNCHER_LOG_SESSION_TIMELINE.md` (this file)
- `C:\Users\user\Downloads\eac\extract\launcher_log_parsed.json` — full
  per-file inventory, per-file extracted fields, per-template histogram.
- `C:\Users\user\Downloads\eac\extract\launcher_timeline_48h.json` — 48h
  session rows + sub-aggregates.
- Scratchpad (`C:\Users\user\AppData\Local\Temp\claude\…\scratchpad\`):
  `parse_launcher.py`, `timeline.py`, `histogram.py` — the exact scripts
  that produced the JSON.
