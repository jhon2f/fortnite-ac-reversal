# HANDS_ON_RUNBOOK — OPSEC verification dossier

- **Target:** `C:\Users\user\Downloads\eac\HANDS_ON_RUNBOOK.md` (42,875 B, mtime 2026-12-05 19:06)
- **Lens:** opsec — hunt for leaks of Sam's HWID, email, user username, EpicSessionGUID, api keys, local IPs, AppCompatCache paths, or any identifier re-usable across machines.
- **Scope:** READ-ONLY. No process memory, no driver, no launches. All findings are byte-anchored into the runbook file.
- **Verdict:** **partial** — the runbook was supposed to be shareable prose. It is not. The OPSEC footer itself contains the one PII the hard-rule forbids leaving the machine, and the user username is baked into every copy-paste command.

---

## Summary counts

| Category | Count |
|---|---|
| Email (`[REDACTED]`) occurrences | **2** (lines 899, 912) |
| `C:\Users\user\...` path literals (username leak) | **30** (lines 3, 28, 36, 45, 55, 63, 154, 197, 244, 293, 337, 379, 431, 493, 551, 592, 603, 627, 651, 654, 662, 704, 750, 805, 853, 860, 861, 866, 898/905/907/908/909 cluster) |
| `user` as literal identity (not inside a path) | **2** (lines 28, 420) |
| "Sam" as live-account identifier | **2** (lines 547, 632) |
| Live-rotating stub filename + SHA256 (per-machine fingerprint at capture time) | **1** pair (lines 10-11) |
| Fortnite/EAC deployment id `62a9473a2dca46b29ccf17577fcf42d7` | **3** (lines 36, 851 [inferred shown as line 867 in --NoAutoStop block], 867) |
| Scratchpad session guid pair `cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10` | **1** (line 40) |
| Local IPs / MAC / HWID / EpicSessionGUID / API keys | **0** direct literals (but see F-07 for the fingerprint-equivalent) |
| AppCompatCache paths | **0** direct, but user-rooted install paths serve the same cross-machine correlation role |

**Total distinct opsec leaks: 8 findings (see F-01 .. F-08).** The runbook as written cannot be shared outside this machine without redaction.

---

## F-01 — Email leaked **inside the OPSEC footer itself** (CRIT)

- **File:** `HANDS_ON_RUNBOOK.md`
- **Offsets / line anchors:**
  - Line 899 — `[REDACTED]\` inside launcher-log artifacts` (describing what to redact — leaks it in the describing)
  - Line 912 — `` **Hard rule:** `[REDACTED]` never leaves this machine `` (the hard rule prints the thing the hard rule forbids)
- **Why it is a leak:** The computed task text explicitly forbids exfiltrating `[REDACTED]` and bans it from unredacted artifacts. The runbook is an "unredacted artifact": any share of this `.md` to Discord, GitHub Gist, forum paste, or screenshot carries Sam's live Epic email in clear ASCII.
- **Redaction suggestion:**
  ```
  Line 899:  `[REDACTED]`        →  `<USER_EMAIL>` or `okboom[REDACTED]@gmail.com`
  Line 912:  `[REDACTED]`        →  `<USER_EMAIL>`
  ```
  Keep the operational guidance ("redact every artifact before sharing"), strip the exemplar. The redactor doc can carry the literal value in a separate file that is explicitly marked `.gitignore`/`do-not-share`.

## F-02 — `user` username in 30 path literals (HIGH, systemic)

- **File:** `HANDS_ON_RUNBOOK.md`
- **Representative anchors:** lines 3, 28, 34-36, 40, 45, 50, 54-56, 63, 154, 197, 243, 293, 337, 379, 431, 493, 551, 592, 603, 627, 651-653, 660-662, 677-678, 704, 750, 805, 853, 860-861, 866-867, 898, 905, 907-909.
- **Why it is a leak:** Every `cd C:\Users\user\Downloads\eac\...` or `-LiteralPath C:\Users\user\...` burns the Windows profile name into the doc. `user` is Sam's stable handle across systems (pinned through the whole project tree and the agent brief); correlating this username with the UnknownCheats handle, GitHub handle, or Discord presence is a single search away. One-shot cross-system identifier.
- **Redaction suggestion:** replace **every** `C:\Users\user\` with `%USERPROFILE%\` (PowerShell) or `C:\Users\<USER>\`. Example:
  ```
  Line 45:   Set-Location C:\Users\user\Downloads\eac
             → Set-Location $env:USERPROFILE\Downloads\eac
  Line 55:   -LiteralPath C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll
             → -LiteralPath "$env:USERPROFILE\Downloads\eac\binaries\eac_usermode_stub.dll"
  Line 662:  -OnDiskReference 'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll'
             → -OnDiskReference "$env:USERPROFILE\Downloads\eac\EasyAntiCheat.packed (1).dll"
  ```
  Replace the 30 literals in a single `sed` pass before share. The OPSEC_AUDIT.md redactor should be upgraded to do this on `.md` as well as capture artifacts.

## F-03 — `user` named as an **identity**, not just a path (HIGH)

- **File:** `HANDS_ON_RUNBOOK.md`
- **Offsets:**
  - Line 28 — `# 0.1 Open an elevated PowerShell as the user \`user\` (must be in`
  - Line 420 — `` - **Target** = this machine (user). Net kernel debug requires a reboot ``
- **Why it is a leak:** These two lines are not path literals — they explicitly tag `user` as the human operator and the machine's owner. A `sed` that only touches `C:\Users\user\` misses these. Makes the username un-explainable as "just a default Windows profile name."
- **Redaction suggestion:**
  ```
  Line 28:  `as the user \`user\` (must be in`        →  `as the primary local admin user (must be in`
  Line 420: `**Target** = this machine (user).`        →  `**Target** = this machine.`
  ```

## F-04 — "Sam" as live-account identifier (MED)

- **File:** `HANDS_ON_RUNBOOK.md`
- **Offsets:**
  - Line 547 — `` Do not run while logged in to Sam's primary account. ``
  - Line 632 — `Always burner account. Never run on Sam's primary account.`
- **Why it is a leak:** "Sam" is the operator's chat handle in the Potato configuration. Pairing "Sam" + `[REDACTED]` + `user` in one document ties three identifiers across chat / Windows / Epic domains. Anyone with this doc has a correlation triangle.
- **Redaction suggestion:**
  ```
  Line 547: `Sam's primary account`  →  `the operator's primary account`
  Line 632: `Sam's primary account`  →  `the operator's primary account`
  ```

## F-05 — Live-rotating stub filename + SHA256 as per-machine fingerprint (MED)

- **File:** `HANDS_ON_RUNBOOK.md`
- **Offsets:**
  - Line 10 — `` (`eac_usermode_485212454814.dll`, 2026-12-05 04:17:44 UTC, 21 432 bytes) ``
  - Line 11 — `SHA256` `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`
- **Why it is a leak:** The 12-digit rotation suffix `485212454814` plus the exact `LastWriteTime` is a per-machine, per-session fingerprint of the EAC install at generation time. Combined with the deployment id (F-07), an outside observer who ever saw this same rotation name + time in a telemetry blob or support ticket can match it back to this specific box. The SHA256 itself is shared across all machines (pinned-byte-identical stub), so that half is safe; the filename + timestamp pair is the leak.
- **Redaction suggestion:**
  ```
  Line 10:  `eac_usermode_485212454814.dll`, 2026-12-05 04:17:44 UTC, 21 432 bytes
            → `eac_usermode_<13-digit>.dll, <ts redacted>, 21 432 bytes`
  Line 11:  keep the SHA256 (install-invariant), strip the filename+time entirely
            or replace rotation suffix with `<ROT>`.
  ```

## F-06 — Scratchpad session guid pair (LOW-MED)

- **File:** `HANDS_ON_RUNBOOK.md`
- **Offset:** Line 40 — `$sp = "$env:LOCALAPPDATA\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad"`
- **Why it is a leak:** `cee244da0e0ff925` + `62f32574-2cfe-475e-8ed3-aed366f2af10` are harness session identifiers from this Claude Code run. Posting them lets a reviewer correlate this dossier back to the specific run that produced it. Not a direct HWID, but it is a usable correlation key against any other artifact from the same session that was shared elsewhere.
- **Redaction suggestion:**
  ```
  Line 40:  cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10
            → <session-root>\<session-id>
  ```

## F-07 — EAC/Fortnite deployment id `62a9473a2dca46b29ccf17577fcf42d7` (LOW, context-dependent)

- **File:** `HANDS_ON_RUNBOOK.md`
- **Offsets:**
  - Line 36 — `Test-Path 'C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\'`
  - Line 851 — `Deployment id` `62a9473a2dca46b29ccf17577fcf42d7` already resolved on this machine
  - Line 867 — `-DeploymentId 62a9473a2dca46b29ccf17577fcf42d7 ^`
- **Why it is only a MINOR leak:** This GUID is the Fortnite EAC product-side deployment id and is identical for every Fortnite player at this build revision — it is **not** a per-user identifier. However, **in combination** with the user path prefix (F-02) and the rotation fingerprint (F-05) it narrows a global cohort ("every Fortnite install") down to "this specific machine at this specific time." On its own it is fine; left next to F-02/F-05 it stops being fine.
- **Redaction suggestion:** keep the literal when discussing EAC architecture globally; replace with `<DEPLOYMENT_ID>` in any excerpt that is co-located with the user path or the rotation fingerprint.

## F-08 — `C:\Users\user\AppData\Roaming\EasyAntiCheat\...` as an AppData artifact path (MED)

- **File:** `HANDS_ON_RUNBOOK.md`
- **Offset:** Line 36 — `C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\`
- **Why separately called out:** This is the one `AppData\Roaming\...` path in the doc. The mandate specifically called out AppCompatCache-style cross-system path leaks; this `AppData\Roaming\EasyAntiCheat\prod-fn\<deployment>\` path, carried alongside the user profile name, is exactly the cross-system identifier the mandate flagged — anyone who ever saw a Fortnite support log or EAC telemetry with that same `AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\` prefix and `user` as the owning user has a one-to-one match back to this box.
- **Redaction suggestion:** fold into the F-02 global substitution. After `%USERPROFILE%` replacement this line reads `$env:APPDATA\EasyAntiCheat\prod-fn\<DEPLOYMENT_ID>\`, which is architecture-descriptive without being identifying.

---

## Non-findings (checked, clean)

- **EpicSessionGUID / Epic exchange-code / accountId** — line 900 **mentions** them as a redaction target but does not include any live values. Clean.
- **API keys** — line 746 mentions `$env:VT_API_KEY` as an optional env var; no key literal is embedded. Clean.
- **Local IPs / RFC1918** — grep for `192.168`, `10.0.`, `172.(1[6-9]|2[0-9]|3[01])\.` → zero hits. Clean.
- **MAC / HWID literals** — the SHA256 on line 11 is the pinned-stub hash, identical across installs, not an HWID. Clean on its own; see F-05 for why the paired filename+time is the actual leak.
- **AppCompatCache** — no `AppCompatCache` / `ShimCache` / `amcache.hve` paths in the doc. Clean.
- **BCD / debug key literals** — lines 468-473 reference `G005_debug_key.txt` as a filename only; no key material is embedded. Clean.
- **Deployment hashes of real captures** — `summary.policy_blob_sha256` (line 874) is described as a future output, not populated. Clean.

---

## Share-readiness verdict

- **Current state:** the runbook as written is **operator-only**. Treat it exactly like `OPSEC_AUDIT.md` warns about capture artifacts — do not share this `.md` outside this machine, not even as a screenshot, without running the F-01 .. F-08 redactions above.
- **Minimum redaction to make shareable:**
  1. F-01 global-replace `[REDACTED]` (2 hits).
  2. F-02 global-replace `C:\Users\user\` → `$env:USERPROFILE\` or `C:\Users\<USER>\` (30 hits).
  3. F-03 strip the two bare `user` identity lines (2 hits).
  4. F-04 global-replace `Sam's primary account` → `the operator's primary account` (2 hits).
  5. F-05 redact rotation filename + timestamp on line 10; keep the SHA256.
  6. F-06 replace scratchpad guids on line 40.
  7. F-07/F-08 roll into F-02 substitution (they share the same line).
- **Suggested mechanical implementation:** extend `opsec_redact.py` (the one the footer references but doesn't materialize) with these eight substitution rules and a `--target md` mode so it can redact the runbook itself, not just capture bundles. Run it against a **copy**, never in place, per `OPSEC_AUDIT.md §0`.

End of OPSEC verification dossier.
