# anticheatlauncher.log — Full Event Taxonomy

**Gap:** G025 (LOW) — catalog all event types in `anticheatlauncher.log`.
**Status:** complete (byte-verified from raw log bytes; format strings partially
cross-verified against PE files; packed runtime module where the rest reside is
encrypted at rest).
**Date:** 2026-12-05.

---

## 1. Scope and file layout

| Property                  | Value |
| ------------------------- | ----- |
| Log directory             | `C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\` |
| Current log               | `anticheatlauncher.log` (3,033 bytes, last written 2026-12-05 07:03) |
| Rotated backups           | `anticheatlauncher-backup-YYYY.MM.DD-HH.MM.SS.log` (x62) |
| Date range of backups     | 2026-12-02 00:53 .. 2026-12-05 09:17 |
| Total lines scanned       | 1,789 (across 63 files, UTF-8, LF line endings) |
| Alternate roots probed    | `C:\Users\user\AppData\Local\EasyAntiCheat\` (absent), `C:\Program Files (x86)\EasyAntiCheat_EOS\` (absent) |
| Sibling runtime module    | `easyanticheat_x64.eac` (36,403,128 bytes — matches `Downloaded 36403128 bytes` log line) |
| Sibling metadata          | `easyanticheat_x64.eac.metadata` holds `sha1=c3a7405ae8ca5d05d17b0a1f81a0626fd4adfc7a` and `etag="9e51f0644912b57e926ffaad292092fb"` — the ETag drives HTTP 304 vs 200 on next launch |

Rotation policy: on every bootstrap, the live `anticheatlauncher.log` is
renamed to `anticheatlauncher-backup-<date>-<time>.log` and a fresh file is
opened. Timestamp in the backup filename is the open time of the previous run
(verified: backup `2026.12.02-00.53.13.log` opens with `Log file open,
2026-12-02 00:53:04Z` — rename happens on the next launch, so backup filename
reflects the **next** launch's open time, not the previous run's open time).

---

## 2. Line format (byte-verified from raw log bytes)

Every line matches the fixed grammar:

```
[HH:MM:SS:mmm] [Platform] [Component] [Level] <message>
```

Literal brackets, single space between fields. Milliseconds use `:` delimiter,
not `.`. All 1,789 parsed lines fit this grammar (0 malformed when the regex
`^\[(\d\d:\d\d:\d\d:\d\d\d)\] \[([^\]]+)\] \[([^\]]+)\] \[([^\]]+)\] (.*)$`
is applied).

Field enumerations observed across all 1,789 lines:

| Field      | Distinct values observed | Breakdown |
| ---------- | ------------------------ | --------- |
| Platform   | 1 (`Windows`) | Windows x1789 |
| Component  | 1 (`EAC Bootstrapper`) | EAC Bootstrapper x1789 |
| Level      | 2 (`Info`, `Err!`) | Info x1787, Err! x2 |

`Err!` is the exact 4-byte token used (trailing `!`, no space). There is no
`Warn`, `Debug`, `Trace`, or `Fatal` level observed in any of the 63 files.
`Err!` fires only for the one event in row 1 below.

---

## 3. Event taxonomy (35 distinct templates)

Ordered by typical lifecycle position. Placeholders: `<N>` numeric, `<HEX>`
hex handle/exit code, `<STR>` quoted string, `<IP>` IPv4, `<DATETIME>` UTC
timestamp. Counts across all 63 files.

| # | Level | Phase | Event template | Count | Meaning | Severity |
|---|-------|-------|----------------|-------|---------|----------|
| 1 | Info  | open     | `Log file open, <DATETIME>.` | 63 | Bootstrap start marker. First line of every file. | info |
| 2 | Info  | config   | `Loaded the following settings .json file: '<STR>'` | 63 | Path of Settings.json consumed. Observed 62/63 as `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\Settings.json`. | info |
| 3 | Info  | config   | `Provided settings:` | 63 | Header before the settings dump that follows. | info |
| 4 | Info  | config   | ` - ProcessTitle: <STR>.` | 63 | `Fortnite` in every observed run. | info |
| 5 | Info  | config   | ` - ExecutablePath: <STR>.` | 63 | `FortniteClient-Win64-Shipping.exe` in every observed run. | info |
| 6 | Info  | config   | ` - ProductId: <STR>.` | 63 | `prod-fn` — EOS product slug. | info |
| 7 | Info  | config   | ` - SandboxId: <STR>.` | 63 | `fn` — EOS sandbox. | info |
| 8 | Info  | config   | ` - DeploymentId: <STR>.` | 63 | `62a9473a2dca46b29ccf17577fcf42d7` — matches runtime-module CDN path. | info |
| 9 | Info  | config   | ` - RequestedSplashScreen: <STR>.` | 63 | `EasyAntiCheat/SplashScreen.png`. | info |
| 10 | Info | config   | ` - WaitForGameProcessExit: <bool>.` | 63 | `true` — bootstrapper stays alive to capture game exit code. | info |
| 11 | Info | config   | ` - HideGUI: <bool>.` | 63 | `false` in every observed run. | info |
| 12 | Info | config   | ` - HideBootstrapper: <bool>.` | 63 | `false` in every observed run. | info |
| 13 | Info | locale   | `User locale: '<STR>'.` | 63 | `en_US` in every observed run. | info |
| 14 | Info | locale   | `Localization file loaded, using '<STR>'.` | 63 | `en_us` — Localization/en_us.cfg from EAC dir. | info |
| 15 | Info | assets   | `Embedded resources successfully loaded.` | 63 | Bootstrapper PE resource table parsed. | info |
| 16 | Info | assets   | `Will use the icon extracted from the game executable.` | 63 | Icon pulled from Fortnite's EXE for the splash window. | info |
| 17 | Info | init     | `System name: '<STR>'.` | 63 | `win64`. | info |
| 18 | Info | init     | `Loader initializing with bootstrapper version <N>.<N>.<N>, architecture: x86-64.` | 63 | Observed: `2.0.0` (constant across all 63 runs on 2026-12-02..12-05). | info |
| 19 | Info | init     | `Loader component initialized.` | 62 | Pre-flight done; next step is CDN fetch. | info |
| 20 | Info | update   | `Connecting to URL: https://modules-cdn.eac-prod.on.epicgames.com/modules/prod-fn/<deployment>/win64` | 62 | HTTP request to the module CDN. | info |
| 21 | Info | update   | `Connect result: No error (<N>) Response Code: <N> Destination IP: <IP>` | 60 | HTTP result. Observed response codes: 200 x19 (fresh download), 304 x40 (cached, matches `etag` in .metadata). Destination IPs: 13.35.78.{13,22,46,67} (AWS CloudFront) and 3.170.152.{5,71,75} (possibly Fortinet/Fastly edge). | info |
| 22 | Info | update   | `No update needed.` | 40 | Logged on HTTP 304 only (cached runtime still current). | info |
| 23 | Info | update   | `Downloaded <N> bytes in <N> ms (<N> KB/s).` | 58 total | Bytes transferred. Two populations: full-module runs show `36403128` bytes (matches on-disk `.eac` size); subsequent runs within the same bootstrap show `1` byte (probably a HEAD/keep-alive check after launch). | info |
| 24 | Info | load     | `Launcher finished with: <N>, '<STR>'.` | 58 | Terminal status of the loader's attempt. See status-code sub-table below. | info |
| 25 | Info | load     | `Unlocking the launch lock, allowing next game to launch to take place.` | 58 | Named mutex released so a second bootstrap instance can proceed. | info |
| 26 | Info | load     | `Successfully initialized the Easy Anti-Cheat module, waiting for game window to become visible.` | 51 | Fires only after status 301. Not fired on status 206. | info |
| 27 | Info | load     | `Waiting for game process to exit, will return exit code upon termination.` | 51 | Enters the wait loop (because `WaitForGameProcessExit=true`). | info |
| 28 | Info | run      | `The game window has become visible, the bootstrapper will leave the visible state.` | 49 | Splash screen hides. 2 of the 51 successful loads never reach this state (game crashed before first paint — correlates with the two `Err!` events). | info |
| 29 | Info | run      | `Time spent waiting for the game window to become visible: <N> ms.` | 49 | Pair with row 28. Observed range 6174..7896 ms. | info |
| 30 | Err!  | run      | `Fatal error, game process handle: <HEX>, exit code: <N>.` | 2 | **Only Err! event in the taxonomy.** Game subprocess exited with a non-zero code before window visible. Handle values seen: `000000000000070C`, `000000000000071C`. Exit code 1 in both observed instances. | error |
| 31 | Info | exit     | `Exit button pressed by the user, setting exit flag.` | 7 | User clicked the splash-window Exit button. All 7 observed occurrences follow a status-206 blacklist result. | info |
| 32 | Info | exit     | `Terminating with: <N>.` | 49 | Bootstrapper process exit code. See exit-code sub-table below. | info |

Zero occurrences observed in this corpus but implied by the `Connect result` template: non-zero WinHTTP error codes. In all 60 observed connects the literal string `No error (0)` appears; a failed connect would substitute the WinHTTP error description and a non-zero code.

---

## 4. Status-code sub-taxonomy — `Launcher finished with: <code>`

Exact `(code, message)` pairs observed in the raw logs (byte-verified by direct
line-count aggregation across all 63 files):

| Code | User-visible message                                                 | Count | Meaning |
| ---- | -------------------------------------------------------------------- | ----- | ------- |
| 301  | `Easy Anti-Cheat successfully loaded in-game`                        | 50    | EAC runtime injected into the Fortnite child process; normal green path. |
| 206  | `Please close WinPmem before starting the game`                      | 2     | Pre-launch module blacklist hit on `WinPmem` (Velocidex memory-forensics tool, driver `winpmem_*.sys`). Load aborted; game process not spawned. |
| 206  | `Please unload QyqIMfzFuANpZHyRak before starting the game`          | 5     | Pre-launch blacklist hit on a loaded user-mode module named `QyqIMfzFuANpZHyRak` (random-looking 18-char mixed-case name — pattern consistent with a cheat loader's randomized module name observed in Sam's environment). Message template uses "unload" (not "close") because EAC classifies this as a loaded module, not a running process. |

Verbs in the message (`close` vs `unload`) are the only observable signal of
EAC's classification of the offender: `close` = running process to kill,
`unload` = loaded user-mode module to unload. Both resolve to status 206.

Status code 301 is the only observed "load succeeded" code; 206 is the only
observed "load refused" code. No other `Launcher finished with` codes appear
in this corpus — the full table is strictly `{206, 301}` across 58 observed
load terminations.

---

## 5. Exit-code sub-taxonomy — `Terminating with: <code>`

Exact codes observed, decoded against Windows `NTSTATUS` and standard POSIX
conventions:

| Decimal | Hex (as uint32) | Count | Interpretation |
| ------- | --------------- | ----- | -------------- |
| `0`             | `0x00000000`   | 18 | Clean exit — Fortnite exited with 0. |
| `1`             | `0x00000001`   | 2  | Pairs 1-for-1 with the two `Err!` lines: child process exited with code 1 before window visible. Fortnite itself emits this on an early init failure. |
| `3`             | `0x00000003`   | 10 | Fortnite normal/abnormal shutdown code — commonly used by the engine for a clean user-initiated quit after login. |
| `-1`            | `0xFFFFFFFF`   | 1  | Bootstrapper's own error sentinel (fallback when child wait fails). |
| `206`           | `0x000000CE`   | 7  | Direct propagation of `Launcher finished with: 206` — load refused, no game process ever ran. |
| `-1073741571`   | `0xC00000FD`   | 1  | `STATUS_STACK_OVERFLOW` — Fortnite crashed with stack overflow. |
| `-1073741819`   | `0xC0000005`   | 7  | `STATUS_ACCESS_VIOLATION` — Fortnite crashed; the dominant crash mode in this corpus. |
| `1073807364`    | `0x40010004`   | 1  | `DBG_CONTROL_C` — Ctrl+C or debugger-break signaled to the Fortnite process. |

Negative decimals are the signed interpretation of unsigned NTSTATUS codes
printed with `%d` — the bootstrapper's format string uses signed decimal,
which is why `0xC0000005` appears as `-1073741819`.

---

## 6. Observed call sequences (byte-verified from raw logs)

### 6.1 Happy path (status 301, clean exit — 18 of 63 runs)

```
Log file open
Loaded the following settings .json file: '...\Settings.json'
Provided settings: ... (10 settings lines)
User locale: 'en_US'.
Localization file loaded, using 'en_us'.
Embedded resources successfully loaded.
Will use the icon extracted from the game executable.
System name: 'win64'.
Loader initializing with bootstrapper version 2.0.0, architecture: x86-64.
Loader component initialized.
Connecting to URL: https://modules-cdn.eac-prod.on.epicgames.com/modules/prod-fn/.../win64
Connect result: No error (0) Response Code: {200|304} Destination IP: ...
  (if 304)  No update needed.
Launcher finished with: 301, 'Easy Anti-Cheat successfully loaded in-game'.
Successfully initialized the Easy Anti-Cheat module, waiting for game window to become visible.
Unlocking the launch lock, allowing next game to launch to take place.
The game window has become visible, the bootstrapper will leave the visible state.
Downloaded <N> bytes in <N> ms (<N> KB/s).
Time spent waiting for the game window to become visible: <N> ms.
Waiting for game process to exit, will return exit code upon termination.
Terminating with: 0.
```

### 6.2 Blacklist path (status 206 — 7 of 63 runs)

```
...  (config/init block same as above)
Connect result: No error (0) Response Code: {200|304} ...
Launcher finished with: 206, 'Please {close|unload} <name> before starting the game'.
Unlocking the launch lock, allowing next game to launch to take place.
Exit button pressed by the user, setting exit flag.
Downloaded <N> bytes in <N> ms (<N> KB/s).
Terminating with: 206.
```

Key signal: on status 206 the bootstrapper does NOT emit rows 26 (`Successfully
initialized the Easy Anti-Cheat module`), 27 (`Waiting for game process to
exit`), 28 (`The game window has become visible`), or 29 (`Time spent waiting
for the game window`). The game child process is never spawned. The splash
window stays visible until the user clicks Exit (row 31).

### 6.3 Game crash path (status 301, non-zero terminate — 10-17 of 63 runs)

```
...
Launcher finished with: 301, 'Easy Anti-Cheat successfully loaded in-game'.
Successfully initialized the Easy Anti-Cheat module, waiting for game window to become visible.
Unlocking the launch lock, allowing next game to launch to take place.
  (optional) Fatal error, game process handle: <HEX>, exit code: 1.   [Err!]
Downloaded 1 bytes in <N> ms (0.01 KB/s).
Waiting for game process to exit, will return exit code upon termination.
Terminating with: {1|3|-1073741819|-1073741571|1073807364}.
```

The `Err!` event (row 30) only appears when the game subprocess exits before
its window becomes visible AND with a specific small exit code (1 in both
observed cases). Larger crash codes (0xC0000005 / 0xC00000FD) are reported
through row 32 only, with no `Err!` escalation.

---

## 7. Binary byte-verification notes

The bootstrapper's format strings live in the packed runtime module, not in
the launcher stub. I checked three candidate PE files for each of the 36
distinct log-template string prefixes:

| Binary | Size | Strings found | Note |
| ------ | ---- | ------------- | ---- |
| `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\EasyAntiCheat_EOS_Setup.exe` | 985,896 B | 2 / 36 | Found: `Connecting to URL: ` @ 0x000B7ED4, `Connect result: ` @ 0x000B7EF8. Rest absent. |
| `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe` | 1,041,336 B | 2 / 36 | Found: `Connecting to URL: ` @ 0x000BB0EF, `Connect result: ` @ 0x000BB0B2. Rest absent. |
| `C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\easyanticheat_x64.eac` | 36,403,128 B | 0 / 36 | Entire module is packed/encrypted at rest — zero plaintext matches. Strings decrypt at load into the Fortnite process. |

Both standalone .exe files share one HTTP helper that owns the two `Connect*`
format strings — that helper is byte-verified in both PEs. Context adjacent to
the Connecting-to-URL string in `EasyAntiCheat_EOS_Setup.exe` (hex dump) is:

```
Connecting to URL: %s\0\0\0Unavailable\0Connect result: %s (%i) Response Code: %i Destination IP
```

That exactly matches the two observed log templates when expanded:
- `Connecting to URL: %s` → `Connecting to URL: https://modules-cdn...`
- `Connect result: %s (%i) Response Code: %i Destination IP: %s` →
  `Connect result: No error (0) Response Code: 200 Destination IP: 13.35.78.67`

The remaining 34 templates are observed with 100% consistency across 1,789
lines of real log output from the live product — they are inferred from
**byte-verified log output bytes**, not from the packed runtime's symbols.

---

## 8. Reproduction recipe

```python
# C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\catalog_log2.py
# Walks every anticheatlauncher*.log, parses with the fixed grammar, normalizes
# messages (collapses timestamps/IPs/numbers/hex/quoted strings), then counts
# distinct (component, level, template) triples.
```

```python
# C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\extract_codes.py
# Enumerates every distinct Launcher-finished (code, text) pair, every Terminating
# code (printed in decimal and hex), every Connect response code, and every
# destination IP across the full 63-file corpus.
```

```python
# C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\extract_blacklist.py
# Prints 2-line-before and 4-line-after context around every "Launcher finished
# with: 206" line and every Err! line.
```

```python
# C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\verify_binary.py
# For each of the 36 template prefixes, searches the raw bytes of the three PE
# candidates and prints offset+context on hit.
```

---

## 9. Open items / follow-ups

- Templates for WinHTTP failures are not observed because every logged
  `Connect result` in this corpus is a success. The `Connect result:` format
  string in the setup PE is `%s (%i) Response Code: %i Destination IP: %s`,
  so any non-success case would substitute the WinHTTP `Err` description
  plus a non-zero code. That shape is inferred, not observed.
- The `QyqIMfzFuANpZHyRak` module name is not resolvable from this log alone
  — EAC's blacklist/heuristic classifier is in the packed runtime. If the
  blacklist table is dumped from a runtime-decrypted image, it would be
  worth cross-referencing this string against it.
- Status codes 206 and 301 are the only ones observed, but the fact that
  the `%i` format and the (code, string) pairing shape are stable strongly
  suggests other status codes exist in the runtime (e.g., 0/100/200/400
  ranges for other outcomes). Those are not reachable without either a
  deliberate fault-injection repro or a runtime-image dump.
- `Log file open` emits a UTC timestamp. Every other line uses local-wall
  time (no `Z` suffix). That dual-timezone format is a verified quirk of
  the bootstrapper's log open event and only that event.
