# META7 — Stub-replacement attack probe

**Goal.** Answer, with evidence: does the EAC service/driver signature-verify
the live-rotating `C:\Windows\System32\eac_usermode_*.dll` stub before loading
it, or does it only check the file name? Can a locally-modified stub with an
invalidated Authenticode PKCS#7 digest be loaded by the next game launch?

The AUDIT master gap report (`AUDIT_2026-12-05_MASTER_GAP_REPORT.md`, line 142)
identifies this as a CRITICAL blind spot — G001 preserves rotations, nobody
asked the inverse. Static reverse of `EasyAntiCheat_EOS.sys` /
`EasyAntiCheat_EOS.exe` can show the *presence* of a `WinVerifyTrust`-style
call path; only a swap probe can prove the *gate is wired to the loader* and
not shadowed by a soft-fail branch.

Four distinct verdict shapes are possible, each diagnostic:

| Verdict | Meaning |
|---|---|
| `REJECTED`          | Launcher logs a signing/certificate/module error. Gate is wired, strict path. |
| `REPLACED_BY_EAC`   | EAC overwrote (or deleted) our patched file during the probe window. Gate is wired via "repair on mismatch" rather than hard-fail. |
| `ACCEPTED_NO_CHECK` | Launcher reports `301, 'Easy Anti-Cheat successfully loaded in-game'` with our hash still live on disk. **Gate is absent or trivially bypassed.** |
| `MIXED` / `INCONCLUSIVE` | Needs a second pass with longer `-WaitSeconds` or manual launch. |

Original byte state is restored in every path — on success, on verdict, on
error, and on Ctrl-C (the `finally` block always fires).

---

## What the kit contains

| File | Role |
|---|---|
| `META7_run.ps1`                | One-shot orchestrator. Elevation check → pick latest-mtime stub → backup bytes + ACL → produce patched copy → verify Authenticode flip → takeown + install patched → monitor log + live-file hash for `-WaitSeconds` → classify verdict → restore in `finally`. |
| `META7_patch_stub.py`          | Pure python. Parses PE with `pefile`, locates the tail-most INT3 (`0xCC`) pad in `.text`, flips exactly one byte (`0xCC` -> `0x90`). File size unchanged. Verified: `.text = [0x400, 0x2000)`, patch lands at `0x1FFE`, Authenticode flips `Valid` -> `HashMismatch`. |
| `META7_restore_from_backup.ps1`| Standalone emergency restore. Point it at `backups\<ts>\`; it reinstalls original bytes, re-applies the ACL snapshot via `icacls /restore`, sets owner back to `NT SERVICE\TrustedInstaller`. |
| `META7_README.md`              | This file. |

All outputs land in `C:\Users\user\Downloads\eac\dynamic_capture\`. No
network traffic. No telemetry.

---

## Byte-verified facts the kit depends on

Scan of `C:\Windows\System32\eac_usermode_485212454814.dll`
(the most-recently-modified rotation at the time of writing):

| Fact | Value | How confirmed |
|---|---|---|
| File size | 21 432 bytes | `Get-Item .Length` |
| `.text` raw bounds | `[0x400, 0x2000)` | `pefile` SectionTable |
| Tail INT3 pad in `.text` | 456 bytes starting at raw `0x1E38` | linear scan for `0xCC` runs |
| Certificate directory (excluded from Authenticode hash) | raw offset `0x2A00`, size `0x29B8` | `DATA_DIRECTORY[IMAGE_DIRECTORY_ENTRY_SECURITY]` |
| Patch offset | `0x1FFE` (penultimate byte of tail INT3 pad) | emitted by `META7_patch_stub.py` |
| Original Authenticode status | `Valid`, signer `CN=Epic Games Inc.` | `Get-AuthenticodeSignature` |
| Patched Authenticode status | `HashMismatch` | `Get-AuthenticodeSignature` on dry-run output |

The patch byte is inside the `.text` raw bounds (hashed by Authenticode) and
*past* the final emitted function (compiler-emitted `0xCC` padding to the
section boundary), so Authenticode breaks and execution semantics do not.

---

## Prerequisites

1. **Windows 10/11 x64.**
2. **Elevated PowerShell** (right-click → Run as Administrator). The script
   calls `takeown` and `icacls` on a file owned by `NT SERVICE\TrustedInstaller`.
3. **Python 3.x on PATH**, with `pefile` installed:

   ```powershell
   python -m pip install pefile
   ```

4. **EAC installed** — at least one `C:\Windows\System32\eac_usermode_*.dll`
   present. Confirmed present on this machine (7 rotations).
5. **An EAC-gated game ready to launch** (Fortnite, Apex, etc.). The script
   does NOT launch it — Sam launches it manually at the prompt so EAC's
   bootstrapper sees a normal user-initiated start.
6. **No other EAC-gated game currently running.** The live stub is likely to
   be in-use (mapped) while another game is up.
7. **Fresh / stable disk space.** Only ~43 KB consumed per probe
   (backup + patched copy).

---

## How to run

### Step 0 — Sanity dry-run (no System32 write)

```powershell
cd C:\Users\user\Downloads\eac\dynamic_capture
powershell -NoProfile -ExecutionPolicy Bypass -File .\META7_run.ps1 -DryRun
```

Confirms the patcher produces a `HashMismatch` copy and the orchestrator
wiring parses. No changes to System32. Takes ~2 seconds.

### Step 1 — Live probe

```powershell
# elevated PowerShell
cd C:\Users\user\Downloads\eac\dynamic_capture
powershell -NoProfile -ExecutionPolicy Bypass -File .\META7_run.ps1 -WaitSeconds 180
```

The orchestrator will:

1. Pick the latest `eac_usermode_*.dll` (override with `-StubPath <full path>`).
2. Resolve the active `anticheatlauncher.log`
   (currently at
   `C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\anticheatlauncher.log`)
   and snapshot its length.
3. Back up original bytes, ACL, and owner.
4. Install the patched stub.
5. Print:

   ```
   ==== LAUNCH THE EAC-GATED GAME NOW (up to 180s). ====
   ```

6. **Launch the game**. The script watches:
   - the live stub's sha256 (replacement / deletion by EAC), and
   - every `anticheatlauncher.log` under `%APPDATA%\EasyAntiCheat` and
     `%LOCALAPPDATA%\EasyAntiCheat`, for new lines matching
     `(?i)signing certificate|module invalid|not trusted|integrity|hash mismatch|signature|verif|reject|failed to load|certificate`
     vs
     `(?i)successfully loaded in-game`.

7. On first decision (or after `-WaitSeconds`), it prints the verdict and
   writes `META7_result_<ts>.json`.

8. **It then restores the original bytes + ACL + owner unconditionally**,
   whether the verdict was reached, Ctrl-C was pressed, or an exception
   was thrown. A sha256 round-trip against the backup confirms the restore.

Total time: ~90 seconds plus however long you wait between the "LAUNCH NOW"
prompt and the game actually clearing the EAC splash.

### Step 2 — If anything goes wrong

If the console closes mid-run, or the restore block itself errors, run:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\META7_restore_from_backup.ps1 -BackupDir "C:\Users\user\Downloads\eac\dynamic_capture\backups\<ts>"
```

It reinstalls `original_eac_usermode_*.dll` → `C:\Windows\System32\<same name>`,
re-applies `stub.acl.txt` via `icacls /restore`, and resets owner to
`NT SERVICE\TrustedInstaller`. It then calls `Get-AuthenticodeSignature` and
prints the live status — expect `Valid`.

---

## What lands on disk

```
dynamic_capture\
    META7_run.ps1
    META7_patch_stub.py
    META7_restore_from_backup.ps1
    META7_README.md
    META7_result_<ts>.json            # verdict + hashes + new log lines
    META7_transcript_<ts>.log         # full console transcript
    backups\
        <ts>\
            original_eac_usermode_<id>.dll    # byte-exact backup
            patched_eac_usermode_<id>.dll     # one-byte-flipped copy
            stub.acl.txt                      # icacls /save snapshot
```

Nothing leaves this directory. No network. No telemetry. No upload. The
HWID, user name, deployment id (`62a9473a2dca46b29ccf17577fcf42d7`), launcher
log path, and any log lines are kept local in the result JSON.

---

## Risks and reversibility

**Only one risk matters: leaving a broken `eac_usermode_*.dll` on disk.**
The entire kit is engineered around that risk.

* Original is backed up *before* any System32 write (`Copy-Item` to
  `backups\<ts>\original_<name>.dll`).
* Install is verified by sha256 immediately after copy — if the installed
  live hash doesn't match the patched hash, the script throws and the
  `finally` block runs immediately.
* The `finally` block is unconditional. It runs on success, on normal
  completion, on `throw`, and on Ctrl-C (`Stop-Transcript` is the only
  other call there, and it does not prevent reversal).
* Restore is verified by sha256 against the backup. A mismatch prints the
  `META7_restore_from_backup.ps1` command line pre-filled with the backup
  dir.
* ACL is snapshotted via `icacls /save` and restored via `icacls /restore`;
  owner is explicitly reset to `NT SERVICE\TrustedInstaller`.

**Secondary risks:**

* If an EAC-gated game is *already* running during the probe, the live
  stub may be mapped and the `Copy-Item` will fail with a sharing violation.
  The orchestrator catches this in the outer `try`, writes the error, and
  the `finally` restore is a no-op because install never happened.
  **Mitigation:** close all EAC-gated games before Step 1.
* If EAC reacts by *replacing the stub with a different file name* on the
  next launch (rotation), our backup for the *old* name is still valid and
  restoring it is still correct — the old file simply becomes an inactive
  rotation. No cleanup needed.
* EAC may ban the account that attempted to launch with an invalidated
  stub. Use a disposable account, not Sam's main.

**No irreversible operation exists in this kit.** No partition write, no
registry delete, no service reconfig, no driver load.

---

## Interpretation key

Open `META7_result_<ts>.json`. The relevant fields:

* `verdict` — one of the four shapes in the table above.
* `sig_original.status` — must be `Valid`. If not, the stub was already
  tampered with on this machine; the probe is still valid but the baseline
  is non-standard.
* `sig_patched.status` — must be `HashMismatch`. If `Valid`, the patcher
  didn't land in the hashed region (file a bug — should be impossible given
  the byte-verified offset).
* `live_sha256_after_install` — must equal `patched_sha256`. Otherwise the
  copy was intercepted.
* `replaced_by_eac` — if `true`, the next step in the audit is to catch the
  rewrite via ProcMon (file-create / file-write on
  `C:\Windows\System32\eac_usermode_*.dll`) and identify the writing
  process + stack. That is a separate gap — call it META7.b.
* `new_log_lines` — the exact lines the launcher emitted during the probe
  window. Grep these; include them verbatim in the eventual dossier.

A single probe is *one data point*. Re-run after each EAC content update to
catch regressions in either direction.
