# G028 — `\Device\EasyAntiCheat_EOS` DACL dynamic capture

**Status.** Recipe shipped; result pending the next game session.

**Gap.** `AUDIT_2026-12-05_MASTER_GAP_REPORT.md:188` — "Dump
`\\.\EasyAntiCheat_EOS` DACL live." The security descriptor on the
driver's device object determines which SIDs can open a handle and
therefore reach `IRP_MJ_CREATE`. Static reverse cannot verify it
because the SDDL literal fed to `IoCreateDeviceSecure` is embedded in
the VMProtect-mutated `.rdata` of `EasyAntiCheat_EOS.sys` and cannot
be carved out without stepping the VM. The kernel object exists only
while the demand-start service `EasyAntiCheat_EOSSys` is `RUNNING`, so
the reading has to happen with the game live.

**Classification before capture.** `[inferred]` from
`EAC_MASTER_DOSSIER.md:611` — "IoCreateDeviceSecure → restrictive
SDDL (LocalSystem + service token GENERIC_ALL only)." Promotes to
`[byte-verified]` once the dumper produces a non-null `sddl` in the
JSON report and every SID resolves cleanly via `LookupAccountSidW`.

---

## Target names (byte-verified in static corpus)

| Role | Name | Static evidence |
|---|---|---|
| Service / driver subkey | `EasyAntiCheat_EOSSys` | `EAC_IDENTIFIERS.md:70`, `EAC_IPC_ARCHITECTURE_CRACKED.md:130`, `EAC_MASTER_DOSSIER.md:335,345,347`, `LIVEDUMP_CONSOLIDATED_ANALYSIS.md:47` |
| Driver object | `\Driver\EasyAntiCheat_EOSSys` | `FULL_EAC_DUMP_NOV22_2026_v2.md:133`, `LIVEDUMP_CONSOLIDATED_ANALYSIS.md:47,64` |
| Device object | `\Device\EasyAntiCheat_EOS` | `CORRECTIONS.md:107`, `EAC_MASTER_DOSSIER.md:539,611,627`, `FULL_EAC_DUMP_NOV22_2026_v2.md:134` |
| User-mode symlink | `\\.\EasyAntiCheat_EOS` | `EAC_IPC_ARCHITECTURE_CRACKED.md:64,94,144`, `EAC_MASTER_DOSSIER.md:324`, `EAC_USERMODE_STUB_ANALYSIS.md:78,155`, `EAC_USERMODE_STUB_IPC_DISPATCHER.md:318` |
| Minifilter instance label | `"EasyAntiCheat_EOSSys" "327530"` | `LIVEDUMP_CONSOLIDATED_ANALYSIS.md:152,205` |

## Recipe

Shipped three artifacts under `C:\Users\user\Downloads\eac\dynamic_capture\`:

| File | Role |
|---|---|
| `C:\Users\user\Downloads\eac\dynamic_capture\G028_dump_dacl.py` | ctypes-only Python. Opens the device with `0`, `READ_CONTROL`, and `READ_CONTROL \| ACCESS_SYSTEM_SECURITY` against both the `\\.\` symlink and the `\\?\GLOBALROOT\Device\…` NT path. Calls `GetKernelObjectSecurity` with `OWNER \| GROUP \| DACL \| LABEL` (and `SACL` when `ACCESS_SYSTEM_SECURITY` is held). Converts the self-relative SD to SDDL via `ConvertSecurityDescriptorToStringSecurityDescriptorW`. Parses the SDDL, resolves every SID via `LookupAccountSidW`, writes JSON + text + raw bytes. |
| `C:\Users\user\Downloads\eac\dynamic_capture\G028_wait_and_capture.ps1` | PowerShell orchestrator. Self-elevates. Polls `sc query EasyAntiCheat_EOSSys` until `STATE : 4 RUNNING`. Fingerprints the live driver with `driverquery /v` and `sc qc`. Invokes the Python dumper. Logs the whole session via `Start-Transcript`. |
| `C:\Users\user\Downloads\eac\dynamic_capture\G028_run.bat` | Double-click entry point. |
| `C:\Users\user\Downloads\eac\dynamic_capture\G028_README.md` | Prereqs, parameters, output schema, risks, interpretation guide, promotion checklist. |

**Zero third-party dependencies.** ctypes ships with CPython; `sc.exe`,
`driverquery.exe`, `powershell.exe` ship with Windows. No pip install.
No downloads.

**Zero mutations.** No `DeviceIoControl`, no `ChangeServiceConfig`, no
registry writes, no file writes outside
`C:\Users\user\Downloads\eac\dynamic_capture\`, no network traffic.
Only `IRP_MJ_CREATE` + `IRP_MJ_CLOSE` on the device object, which is
indistinguishable from Sysinternals `WinObj` / `AccessChk` enumerating
device DACLs.

**Reversal.** None required. The handle is closed inside each probe's
`finally` block; no state outlives the python process.

## How Sam runs it

1. Launch Fortnite (or any EAC title — the launcher is what triggers
   `StartService(EasyAntiCheat_EOSSys)`). Alternatively: start the
   `.bat` first, it waits.
2. Double-click
   `C:\Users\user\Downloads\eac\dynamic_capture\G028_run.bat`.
3. Accept the UAC prompt.
4. Elevated session polls, fingerprints, dumps, writes
   `G028_dacl_<yyyymmdd_HHmmss>.{json,txt,bin}` +
   `G028_session_<yyyymmdd_HHmmss>.log` beside the scripts.
5. Keypress exits.

Total active time once the driver is up: 3–5 s.

## Expected output shape

The inferred DACL from `EAC_MASTER_DOSSIER.md:611`:

```
O:SYG:SYD:P(A;;GA;;;SY)(A;;GA;;;S-1-5-80-<hash("EasyAntiCheat_EOSSys")>)
```

* `O:SY G:SY` — Owner / Group = `NT AUTHORITY\SYSTEM` (`S-1-5-18`).
* `D:P` — DACL protected (no inheritance).
* `(A;;GA;;;SY)` — Allow SYSTEM `GENERIC_ALL`.
* `(A;;GA;;;S-1-5-80-…)` — Allow the `NT SERVICE\EasyAntiCheat_EOSSys`
  per-service SID `GENERIC_ALL`. Resolvable with
  `sc.exe showsid EasyAntiCheat_EOSSys`.

**Interpretation rule.** Any ACE in the captured DACL that grants
rights to a principal other than `NT AUTHORITY\SYSTEM` or the
`EasyAntiCheat_EOSSys` service SID — e.g. `BUILTIN\Administrators`,
`NT AUTHORITY\Authenticated Users`, `Everyone`, an `S-1-5-21-*` user
SID — is a surprise and gets its own dossier entry. An `S-1-5-11`
(`Authenticated Users`) ACE, in particular, would be material: it
would mean any logged-in user can at least open the device handle and
trigger the per-EPROCESS auth path in `IRP_MJ_DEVICE_CONTROL`
(`EAC_FINAL_DOSSIER.md:73`) instead of being short-circuited at
`IRP_MJ_CREATE`.

## Verification before promotion

Per `CLAUDE.md` and project convention, this entry stays `[inferred]`
until the dumper's JSON shows:

1. At least one `probes[*].best.sddl` non-null.
2. `probes[*].best.parsed.owner.account` and
   `…parsed.dacl.aces[*].account` resolved via `LookupAccountSidW`
   (not left as bare `S-1-…`).
3. The raw SD bytes (`G028_dacl_*.bin`) committed to the repo so later
   re-parsing is byte-reproducible.
4. The resulting SDDL cross-checked against the handler-authorisation
   logic in `EAC_MASTER_DOSSIER.md §15` and `EAC_FINAL_DOSSIER.md:73`.

## Dry-run confirmation

Scripts were sanity-checked with the driver *not* loaded on
2026-12-05 14:14. Both the PowerShell and the Python parse cleanly;
the Python's six probes each returned `err=2
("The system cannot find the file specified.")` — which is the
correct behaviour when `\Device\EasyAntiCheat_EOS` does not exist as
a kernel object, confirming the error-path reporting is wired
correctly. Dry-run artifacts were deleted; capture directory is
clean.
