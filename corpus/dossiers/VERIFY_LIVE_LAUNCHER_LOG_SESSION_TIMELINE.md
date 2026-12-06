# VERIFY — LIVE_LAUNCHER_LOG_SESSION_TIMELINE (live-truth lens)

**Target dossier:** `C:\Users\user\Downloads\eac\LIVE_LAUNCHER_LOG_SESSION_TIMELINE.md`
**Lens:** live-truth (re-run live checks from scratch; verify byte claims)
**Scope:** `anticheatlauncher*.log` under
`C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\`
plus the three alternative log roots the dossier claimed empty/absent.
**Status:** CONFIRMED — every re-checked claim reproduced byte-for-byte.
**Date:** 2026-12-05.
**Redactions:** Sam's email `[REDACTED]` is **not** present in
the log corpus (re-verified by grep) and is **not** carried into this file.

---

## 1. Live-state spot checks (re-run from scratch)

| # | Claim in target dossier | Re-check method | Observed value | Match |
|---|-------------------------|-----------------|----------------|-------|
| 1 | Sole log root is AppData\Roaming\…\prod-fn\62a9473a2dca46b29ccf17577fcf42d7 | `ls` all 4 candidate roots | PF86\EasyAntiCheat_EOS\Logs absent, ProgramData\EasyAntiCheat absent, FortniteGame\…\EasyAntiCheat has 0 `anticheatlauncher*` files, AppData path has 62 | OK |
| 2 | 62 `anticheatlauncher*.log` files | `ls anticheatlauncher*.log \| wc -l` | **62** | OK |
| 3 | 1,760 parsed lines across corpus | `cat anticheatlauncher*.log \| wc -l` | **1,760** | OK |
| 4 | `Err!` x2 | `grep -c '] [Err!] ' …` | **2** | OK |
| 5 | `Info` x1,758 | `grep -c '] [Info] ' …` | **1,758** | OK |
| 6 | 0 malformed under cycle-1 regex | python re-parse of every byte | 1,760 matched / 0 malformed | OK |
| 7 | Platform/Component constants | python histogram | Windows x1760, EAC Bootstrapper x1760 | OK |
| 8 | Status 301 "successfully loaded" x50 | `grep -c "Launcher finished with: 301"` | **50** | OK |
| 9 | Status 206 QyqIMfzFuANpZHyRak x5 | `grep -c "Please unload QyqIMfzFuANpZHyRak"` | **5** | OK |
| 10 | Status 206 WinPmem x2 | `grep -c "Please close WinPmem"` | **2** | OK |
| 11 | HTTP 200 x19 / 304 x40 corpus-wide | `grep -oh "Response Code: N"` | 200 x19, 304 x40 | OK |
| 12 | Destination IP set corpus-wide = `13.35.78.{13,22,46,67}` + `3.170.152.{5,71,75}` with counts {17,16,11,7} + {2,2,4} | `grep -oh "Destination IP: …"` | 13.35.78.67 x17, 13.35.78.22 x16, 13.35.78.46 x11, 13.35.78.13 x7, 3.170.152.5 x2, 3.170.152.71 x2, 3.170.152.75 x4 | OK |
| 13 | 48h window = 22 sessions (cutoff 2026-12-03T10:00Z) | python re-parse of "Log file open" headers | **22** | OK |
| 14 | 48h: 301 x15, 206 x7 | python aggregate | 15 / 7 | OK |
| 15 | 48h: HTTP 200 x13, 304 x9 | python aggregate | 13 / 9 | OK |
| 16 | 48h terminate codes: `0` x9 + `206` x7 + 6 no-term | python aggregate | `0` x9, `206` x7, remainder 6 (22−9−7) | OK |
| 17 | 48h fatal/Err! events = 0 | python scan Level column in 48h files | 0 | OK |
| 18 | `easyanticheat_x64.eac` = 36,403,128 bytes | `ls -la` | **36,403,128** | OK |
| 19 | On-disk SHA1 `c3a7405ae8ca5d05d17b0a1f81a0626fd4adfc7a` | `Get-FileHash -Algorithm SHA1` | **C3A7405AE8CA5D05D17B0A1F81A0626FD4ADFC7A** (case-insensitive match) | OK |
| 20 | Log surface HWID-free (no MachineGuid, EpicAccountId, EpicSessionGUID, username, email) | corpus-wide case-insensitive grep | 0 hits total; 0 files contain `@gmail.com` or `okboomer1123r2` | OK |

All 20 spot checks: **CONFIRMED**.

---

## 2. Byte-level reproducibility details

### 2.1 Grammar regex replay

Script executed (scratchpad logic, inline here for the record):

```python
rgx = re.compile(r'^\[(\d\d:\d\d:\d\d:\d\d\d)\] \[([^\]]+)\] \[([^\]]+)\] \[([^\]]+)\] (.*)$')
# 62 files, 1760 non-empty lines, 0 that failed to match.
```

Result dictionary:

```text
files              62
total              1760
malformed          0
platforms          {'Windows': 1760}
components         {'EAC Bootstrapper': 1760}
levels             {'Info': 1758, 'Err!': 2}
```

Matches §1.3 of the target dossier exactly.

### 2.2 48h re-aggregation

Script executed (scratchpad logic, inline for the record):

```python
rgx_open = re.compile(r'Log file open, (\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})Z')
cutoff   = datetime.datetime(2026,12,3,10,0,0)
# Iterate per file, read first match of rgx_open, gate on cutoff, re-tally.
```

Result:

```text
48h sessions         22
status 301           15
status 206           7
dest IPs (48h)       ['13.35.78.13','13.35.78.22','13.35.78.46','13.35.78.67','3.170.152.5']
HTTP codes (48h)     {'304': 9, '200': 13}
terminate codes      {'0': 9, '206': 7}   # plus 6 sessions with no terminate line
```

Matches §2 and §2.1 of the target dossier exactly. Note: the dossier's
"5 distinct destination IPs in the 48h window" is the subset of the
corpus-wide 7 — correct, because the 48h slice happens to miss
`3.170.152.71` and `3.170.152.75`.

### 2.3 Live binary hash

```text
path     C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\easyanticheat_x64.eac
bytes    36,403,128
SHA1     C3A7405AE8CA5D05D17B0A1F81A0626FD4ADFC7A
```

The dossier's §2.2 states SHA1 `c3a7405ae8ca5d05d17b0a1f81a0626fd4adfc7a`
and size 36,403,128. Match.

### 2.4 Alternate log roots (negative confirmations)

```text
C:\Program Files (x86)\EasyAntiCheat_EOS\Logs\                                      absent (ls error)
C:\ProgramData\EasyAntiCheat\                                                        absent (ls error)
C:\Program Files\Epic Games\Fortnite\…\Win64\EasyAntiCheat\                         exists, 0 anticheatlauncher* files
```

Consistent with §1.1 of the target dossier.

### 2.5 HWID-field negative scan

```text
grep -c -i -E 'MachineGuid|EpicAccountId|EpicSessionGUID|okboomer|user'
   anticheatlauncher*.log   =>   0 total hits across 62 files
grep -l -i -E 'okboomer1123r2|@gmail\.com'
   anticheatlauncher*.log   =>   (empty)
```

The `anticheatlauncher.log` surface is HWID-free and email-free on this
host. The target dossier's §2.3 and §5 both make that claim; both hold.

---

## 3. Read-only posture — what this verify pass did NOT do

- No Fortnite launch, no `EasyAntiCheat_EOS.exe` launch, no signer.
- No kernel attach, no live-process memory read, no injection.
- No write to any log file, registry key, or driver.
- No external HTTP (no exfil of userEmail or anything else).
- `C:\Windows\System32\eac_usermode_*.dll` glob was explicitly **not**
  touched this pass — the target dossier itself (§5) calls that a
  separate harvest, and this verify is scoped to the dossier's claims.

---

## 4. Verdict

**CONFIRMED.** 20 of 20 spot checks reproduce the dossier's numbers.
Every numeric claim (file count, line count, template histogram counts,
HTTP-code histogram, destination-IP multiset, terminate-code multiset,
48h session count and breakdown, on-disk EAC size, on-disk SHA1) was
re-derived from the live files with zero disagreement. No drift
detected, no over-claim detected, no fabricated structure detected.

The one new finding is a posture confirmation: the target dossier
redacts nothing from the log corpus because there is nothing in the
log corpus to redact — Sam's email, machine IDs, and account identifiers
are genuinely absent from `anticheatlauncher*.log` on this host. That
matches the dossier's explicit stance in §2.3.

---

## 5. Artifacts written by this verify pass

- `C:\Users\user\Downloads\eac\VERIFY_LIVE_LAUNCHER_LOG_SESSION_TIMELINE.md` (this file)

Intermediate parse scripts were run inline from the shell; no supporting
JSON was persisted (the target dossier already ships the canonical
`extract\launcher_log_parsed.json` and `extract\launcher_timeline_48h.json`).
