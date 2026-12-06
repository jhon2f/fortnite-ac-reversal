# META7 — Stub-replacement attack probe (gap-close dossier)

**Gap.** `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` line 142:
*"Stub-replacement attack surface never probed. G001 preserves the rotating
stub. Nobody asked the inverse: does the service/driver signature-verify a
replacement stub? Can it be swapped?"*

**Status.** Cannot be closed statically — requires exercising the live
loader. This dossier delivers a complete, reversible dynamic-capture kit.

**Static reverse delivered up to this point** (byte-verified where
possible, inferred where marked):

| Fact | Value | Source |
|---|---|---|
| 7 rotating stubs resident | `C:\Windows\System32\eac_usermode_{167843594496242,2969293106727,359545614811,458736112379,485212454814,487617582429,5382141413745}.dll` | `Get-ChildItem` enumeration |
| All 7 sizes identical | 21 432 bytes | `Get-Item .Length` |
| Latest-mtime rotation | `eac_usermode_485212454814.dll` (2026-12-05 04:17:44) | NTFS mtime |
| Latest stub signer | `CN=Epic Games Inc., O=Epic Games Inc., ...` via DigiCert Trusted G4 CSC RSA4096 SHA384 2021 CA1 | `Get-AuthenticodeSignature` |
| Latest stub `.text` raw bounds | `[0x400, 0x2000)` | `pefile` section table |
| Tail INT3 pad in `.text` | 456 bytes @ raw `0x1E38` through `0x2000` | linear scan |
| Certificate directory (hash-excluded) | raw offset `0x2A00`, size `0x29B8` | `DATA_DIRECTORY[IMAGE_DIRECTORY_ENTRY_SECURITY]` |

**Inferred, not yet byte-verified** (this is what the probe decides):

* Whether `EasyAntiCheat_EOS.sys` and/or `EasyAntiCheat_EOS.exe` call
  `WinVerifyTrust` (or equivalent kernel `CiValidateImageHeader` /
  `MinCrypK_*`) on the stub before `LdrLoadDll`.
* Whether a soft-fail branch exists: logs the mismatch but loads anyway.
* Whether EAC *repairs* a mismatched stub rather than rejecting it.

## Why this needs dynamic capture

The static evidence in this repo (search for "signing certificate" in
`ADLL_ALL_UNIQUE_STRINGS.md` line 109: `"A:Error validating Easy Anti-Cheat
code signing certificate"`) proves a signature-error *string* exists in the
decoded ADLL plaintext. It does not prove:

1. Which call site reaches that string.
2. Whether that call site gates loading or merely logs.
3. Whether the stub is in-scope — `ADLL` is one of many modules in the EAC
   process tree, and the string might refer to the launcher's own signature,
   the game's, or something else.

Dynamic replacement is the only way to distinguish these. The kit does
exactly one thing: replace the live stub with a one-byte-mutated copy whose
Authenticode fails and whose instruction stream is unchanged, then watch for
rejection. Everything else is the launcher's natural response.

## Kit location

`C:\Users\user\Downloads\eac\dynamic_capture\META7_*`

* `META7_run.ps1`                — orchestrator
* `META7_patch_stub.py`          — one-byte patcher
* `META7_restore_from_backup.ps1`— standalone emergency restore
* `META7_README.md`              — runbook, prerequisites, risk notes

Dry-run already executed in this session (no System32 write). Dry-run
output confirmed:

* `before_sha256  052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112`
* `after_sha256   31774c1a8d22066f7c6ecd55d09cca90dfe9669b4e096fa21a17e4c9ed597e49`
* `patch_offset   0x00001FFE`
* `patch_byte     0xCC -> 0x90`
* `sig(orig)      = Valid`
* `sig(patched)   = HashMismatch`

## Verdict categories the kit emits

| Verdict | Loader behaviour | Implication |
|---|---|---|
| `REJECTED` | Launcher emits signature/module error; game does not start. | Hard-fail gate, correctly wired. |
| `REPLACED_BY_EAC` | The live stub's sha256 changes (or the file disappears) during the probe window without the user touching it. | Soft gate: EAC detects mismatch and repairs. |
| `ACCEPTED_NO_CHECK` | `anticheatlauncher.log` emits `301, 'Easy Anti-Cheat successfully loaded in-game'` with our mutated hash still on disk. | **Finding: stub is name-gated, not signature-gated. Local stub-swap primitive is live.** |
| `MIXED` / `INCONCLUSIVE` | Both or neither signal fired within `-WaitSeconds`. | Re-run with larger window or manual launch. |

Each run writes `META7_result_<ts>.json` with: original/patched/live sha256,
pre- and post-Authenticode state, every new `anticheatlauncher.log` line
captured in the window, verdict label, and reasons list.

## Reversibility guarantees (hard)

1. Original bytes copied to `backups\<ts>\original_<name>.dll` **before** any
   System32 write.
2. ACL snapshot via `icacls /save` **before** `takeown`.
3. Install verified by sha256 immediately after `Copy-Item`.
4. `finally` block runs in all exit paths (success, `throw`, Ctrl-C).
   - restores bytes
   - verifies restore by sha256 round-trip against backup
   - re-applies ACL via `icacls /restore`
   - sets owner back to `NT SERVICE\TrustedInstaller`
5. If `finally` itself fails, the console prints the exact
   `META7_restore_from_backup.ps1` command line to run manually.

No telemetry. No network. All outputs local.

## Follow-on gaps the verdict opens

* `REJECTED` → dossier the exact launcher log lines; grep `EasyAntiCheat_EOS.sys`
  for the `WinVerifyTrust` / `CiValidateImageHeader` call site that gated the
  load.
* `REPLACED_BY_EAC` → META7.b: ProcMon capture with filters
  `Path contains eac_usermode AND Operation is CreateFile or WriteFile`,
  identify the writing process + stack.
* `ACCEPTED_NO_CHECK` → META7.c: minimum-viable stub primitive — swap in a
  stub that exports the same symbols but whose code is instrumented (e.g.
  all exports log to a local file). This becomes a kernel-side observation
  channel against EAC's IOCTL contract.
