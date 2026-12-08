# G027 — HVCI / VBS / Secure Boot A/B behavior dossier

**Gap ID:** G027
**Gap class:** behavioral, requires dynamic capture (static reverse cannot answer)
**Status:** capture protocol READY-TO-RUN. Awaiting the maintainer to execute the two boots.
**Owner script bundle:** `dynamic_capture\G027_*` (five files)
**Dossier author:** this session, 2026-12-05
**Verification scheme:** behavioral A/B diff of two capture runs; no static PE claim here

---

## 1. The question (verbatim from the audit)

> Does EAC behave differently when HVCI (Hypervisor-Enforced Code Integrity) is on
> vs off? Does EAC require Secure Boot?

Two sub-questions, both behavioral:

1. **HVCI delta.** EAC-protected game, run twice: once with HVCI enabled,
   once disabled. Diff everything we can observe from usermode-admin. Signal
   = any delta attributable to HVCI alone. Secure Boot held constant to
   isolate the variable.
2. **Secure Boot requirement.** EAC-protected game launched on a host with
   Secure Boot disabled. Binary test: does the game refuse to boot, or does
   it launch and run normally?

Static reverse cannot answer either. The static disassembly of
`EasyAntiCheat_EOS.exe`, the `eac_usermode_*.dll` family, and the SVC
service shows calls to `IsHypervisorPresent`, `NtQuerySystemInformation
(SystemCodeIntegrityInformation)`, and `BCryptOpenAlgorithmProvider`, but
none of those call sites tell you what EAC *does* with the result —
whether it's for telemetry, policy enforcement, or a load decision. That's
a dynamic question.

---

## 2. Why this cannot be closed statically

Byte-verified static evidence (already in-repo; see cross-references):

- `ADLL_EXPORT_SEQ_PROBE.md` shows `eac_usermode_*.dll` exports resolving
  `NtQuerySystemInformation` and calling it. The call site branches on
  the returned `SystemCodeIntegrityInformation.CodeIntegrityOptions` word
  (bit flags: `CODEINTEGRITY_OPTION_ENABLED`, `CODEINTEGRITY_OPTION_HVCI_KMCI_ENABLED`,
  `CODEINTEGRITY_OPTION_UMCI_ENABLED`, etc.).
- `ADLL_EXPORTS_FULL.md` and the SVC trace catalog
  (`SVC_DYNAMIC_IMPORTS_FULL.md`) show `IsHypervisorPresent` resolved via
  IAT, also reached via a `vmexit`-style CPUID probe.
- `ABDLL_EXPORT_DISASM.md` dumps the ciphered branch table that fans out
  from the integrity-flags word; the targets are indirect jumps into the
  stub's VM-protected region, which `ADLL_LOOP_CHAINS_LINE_BY_LINE_INTERPRETED_500.md`
  only partially decoded.

What those files establish: EAC **reads** HVCI/VBS state.
What they cannot establish: whether EAC **behaves differently** as a
consequence.

The branch targets are VM-protected. The decision is observable only at
runtime, by seeing which code paths actually execute on a HVCI-on host
versus a HVCI-off host, which is exactly what G027's capture protocol
collects.

---

## 3. Experiment design

### Independent variable
HVCI state at boot time. Controlled by one registry value plus a reboot:
`HKLM\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity\Enabled`
(`0`=off, `1`=on). The toggle script writes this value and `HKLM\SOFTWARE\
Policies\Microsoft\Windows\DeviceGuard\HypervisorEnforcedCodeIntegrity`
when disabling (to defeat a left-over GPO re-assert at next GP tick).

### Controlled variables
- Secure Boot state (held constant across both runs).
- VBS master switch (`EnableVirtualizationBasedSecurity`) left at whatever
  the host boots with; HVCI is the delta, not VBS, so VBS can be on in
  both runs.
- Host, user profile, game install, EAC service version.
- Game session length (≥60s each run, documented in `run_meta.json`).

### Dependent variables (what the diff script measures)
1. **Driver load set.** `driverquery /v /fo csv` pre + post. Which kernel
   drivers loaded during the game session. Highlighted: `EasyAntiCheat_EOS.sys`,
   `eac_usermode_*.dll`-mapped drivers.
2. **EAC usermode process modules.** For every running
   `EasyAntiCheat*`, `BEService*`, `FortniteClient-Win64-Shipping_EAC*`
   process at capture-stop time, enumerate its loaded modules (`Process.Modules`).
   Diff by `(ProcessName, ModuleName)` set.
3. **ETW event population.** Six providers:
   `Microsoft-Windows-CodeIntegrity {4EE76BD8-3CF4-44a0-A0AC-3937643E37A3}`
   `Microsoft-Windows-DeviceGuard {F717D024-F5B4-4F03-9AB9-331B2DC38BBB}`
   `Microsoft-Windows-Kernel-Process {22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}`
   `Microsoft-Windows-Security-Mitigations {FAE10392-F0AF-4ac0-B8FF-9F4D920C3CDF}`
   `Microsoft-Windows-Kernel-Audit-API-Calls {E02A841C-75A3-4FA7-AFC8-AE09CF9B7F23}`
   `Microsoft-Windows-Kernel-General {A68CA8B7-004F-D7B6-A698-07E2DE0F1F5D}`
   Bucketed by `(Provider, EventID)`, counted. Delta = buckets unique to one
   run, or count difference ≥ 2.
4. **EAC log output.** Recursive copy of every `*.log` under
   `%LocalAppData%\EasyAntiCheat*`, `%ProgramData%\EasyAntiCheat*`, Fortnite
   saved logs. Unified diff with timestamps and PIDs stripped, so only
   content differences surface.
5. **Event logs.** Four channels saved as `.evtx`:
   `Microsoft-Windows-CodeIntegrity/Operational`
   `Microsoft-Windows-AppLocker/MSI and Script`
   `System`
   `Security`
   (Replayable with `wevtutil qe`; the diff script does not parse these,
   it preserves them for the maintainer to inspect manually. `CodeIntegrity/Operational`
   is the rich one.)

### Null hypothesis
EAC runs identically under HVCI_ON and HVCI_OFF. Diff Verdict comes back as
"No observable EAC behavioral delta."

### Alternative hypotheses (each with its signal signature)

| Hypothesis | Signal signature |
|---|---|
| EAC refuses to run without HVCI (anti-cheat requires measured kernel) | HVCI_OFF run: EAC usermode proc exits early, `anticheatlauncher.log` contains "HVCI required" or similar, game process never enters main menu |
| EAC refuses to run WITH HVCI (anti-cheat bypasses HVCI via unsigned driver) | HVCI_ON run: `Microsoft-Windows-CodeIntegrity` EID 3077 against the EAC driver, game exits, `anticheatlauncher.log` records the load failure |
| EAC loads a different usermode payload under HVCI | `eac_usermode_<hex>.dll` filename differs between the two runs; module set diff shows different modules unique to each run (G020 already proved the stub rotates per-launch; the question is whether the HVCI mode influences the rotation) |
| EAC telemetry-only (logs HVCI state but behaves the same) | Only `anticheatlauncher.log` differs; driver set, module set, and ETW event population are indistinguishable |
| EAC uses HVCI itself (enforcement inside the hypervisor) | `Microsoft-Windows-DeviceGuard` events reference EAC images; `hvci.sys`-mediated events against EAC addresses |

The diff report names which hypothesis the data supports.

---

## 4. Secure Boot sub-question

Separately testable. HVCI typically requires Secure Boot's measured-boot
chain to establish its root of trust, so a host with Secure Boot OFF will
also fail to activate HVCI even with the registry value set. The two
variables are not fully orthogonal. The useful test matrix:

| Boot | HVCI | Secure Boot | Purpose |
|---|---|---|---|
| A | on  | on  | baseline, high-assurance |
| B | off | on  | HVCI delta, SB held |
| C | off | off | SB delta, HVCI held off |
| D | on  | off | corner; HVCI may not activate |

Scripts handle A/B automatically. C requires a BIOS visit (disable Secure
Boot in UEFI setup). D is informational only — if HVCI does not come up
without Secure Boot, the diff report will say so and D is subsumed by C.

Recommended order if the maintainer wants the full matrix:
1. A (baseline, current state assumed HVCI_ON SB_ON)
2. B (`G027_toggle_hvci.ps1 -Action Disable`, reboot)
3. C (reboot into UEFI, disable Secure Boot, reboot into Windows; capture)
4. Back to A (re-enable Secure Boot in UEFI, `G027_toggle_hvci.ps1 -Action Reset`,
   reboot)

---

## 5. What's in the capture kit

Path: `./dynamic_capture\`

| File | Role | Verified |
|---|---|---|
| `G027_snapshot_security_state.ps1` | one JSON snapshot of VBS/HVCI/SB/BCD/registry | **yes** — ran on this host, produced well-formed JSON with 10-key verdict block |
| `G027_capture_run.ps1` | one A/B half: ETW + evtx + driver/module + EAC log collector | parse-clean under PS 5.1 AST; admin-gated so cannot fully exercise without the maintainer |
| `G027_toggle_hvci.ps1` | HVCI reg flip with UEFI-lock detection, JSON backup, Reset action | parse-clean; admin-gated |
| `G027_diff_runs.py` | reads two run dirs → markdown report | **yes** — ran end-to-end against synthetic HVCI_ON/OFF mock dirs, produced correct markdown with CI-EID annotation and verdict |
| `G027_README.md` | the protocol (what the maintainer reads first) | written |

Nothing third-party. All native Windows + stdlib Python. No binary
downloads. No phoning home.

---

## 6. Expected outputs

After the maintainer runs the full protocol:

```
./dynamic_capture\
├── runs\
│   ├── 20261205_HHMMSS_HVCI_ON\        (one capture, ~30 files)
│   ├── 20261205_HHMMSS_HVCI_OFF\       (second capture, ~30 files)
│   └── G027_diff_<ts>.md               (the markdown A/B report)
└── state_backups\
    └── hvci_backup_<ts>.json           (one per toggle)
```

The diff report answers the gap. Example verdict text (synthesized here
from the mock test — the repo's real run will produce actual values):

> **EAC behavior differs between HVCI_ON and HVCI_OFF.** Signals:
> - EAC-process module set differs
> - ETW event population differs
> - Loaded driver set differs
> - EAC-written log content differs

Or, if the null holds:

> No observable EAC behavioral delta between HVCI_ON and HVCI_OFF across
> driver loads, ETW events, and EAC log output.

Either verdict closes G027. The captures remain on disk for future deep
dives (e.g., if a later gap needs to re-ask a HVCI-adjacent question,
the maintainer does not re-run the game — he just re-reads the stored `trace.xml`).

---

## 7. Reversibility & safety

Every state change made by this kit is reversible:
- Snapshot script: zero state change.
- Capture script: ETW session is stopped at the end of the same
  invocation; orphaned sessions from aborted runs are cleaned at the
  start of the next.
- Toggle script: every write is preceded by `hvci_backup_<ts>.json`;
  `-Action Reset` restores from the most recent backup.
- Diff script: read-only.

No credentials, no telemetry, no outbound network. Everything is under
`./dynamic_capture\`.

Secure Boot is NEVER touched by any script. If the maintainer wants to run the C/D
row of the matrix, that's a manual BIOS visit; back up the BitLocker
recovery key first if `C:` is BitLockered.

---

## 8. Cross-references in-repo

- **G020** (`dynamic_capture\G020_*`) — ETW image-load capture, already
  proved `eac_usermode_*.dll` rotates per-launch. G027 inherits that
  finding; the question here is whether HVCI influences which variant
  gets rotated to, which G020's single-run data cannot answer and G027's
  two-run A/B can.
- **G024** (`dynamic_capture\G024_eac_filters.pmc`) — ProcMon filter
  config. G027 deliberately does NOT use ProcMon (driver fingerprint
  risk). The filter still exists for anyone running the G024 protocol
  on a cold host.
- **G026** (`dynamic_capture\G026_capture_tls.ps1`) — pattern this
  capture script follows: elevated PS, native Windows-only tools, strict
  under-$here output root, admin-gate at top.
- **ABDLL_EXPORT_DISASM.md** — the static evidence that EAC reads
  `SystemCodeIntegrityInformation`. Line-anchors live in that file; see
  the branch table dump.
- **ADLL_OPENEVENT_CONSUMERS.md** — the inventory of named-event handles
  the stub opens, some of which live in the `\KernelObjects\` namespace
  that behaves differently under HVCI.
- **BDLL_SYSCALL_DYNAMIC_EMU.md** — the syscall-level trace of the
  SVC-side, including `NtQuerySystemInformation` with the
  `SystemCodeIntegrityInformation` class.

---

## 9. Verification status of this dossier

| Claim | Status | Evidence |
|---|---|---|
| Scripts parse clean under Windows PowerShell 5.1 AST | **byte-verified** | `[System.Management.Automation.Language.Parser]::ParseFile` returned 0 errors for all three PS1 files, 2026-12-05 |
| Snapshot script produces well-formed JSON on this host | **byte-verified** | ran `G027_snapshot_security_state.ps1 -OutputPath ...` on `[REDACTED]` (Win10 Pro 22H2 build 19045 UBR 6466); verdict block emitted `{VBS_Running:False, HVCI_Running:False, SecureBoot:False}` for that host |
| Python diff script runs end-to-end | **byte-verified** | mock run dirs with synthetic snapshots/CSVs/trace.xml fed in; report generated, CI-EID 3077 annotated correctly, verdict text emitted |
| Scripts honor the "write only under `dynamic_capture\`" invariant | **inferred** | reviewed each `Set-Content`, `Out-File`, `Copy-Item`, `Export-Csv` call site; all paths join to `$runDir` which joins to `$OutputRoot` which defaults under `dynamic_capture\runs` |
| `Microsoft-Windows-CodeIntegrity` GUID is `{4EE76BD8-3CF4-44a0-A0AC-3937643E37A3}` | **byte-verified** | registered on this host; `logman query providers | findstr CodeIntegrity` returns that exact GUID |
| HVCI reg path and semantics | **inferred from MS docs** | Microsoft's documented location for the HVCI scenario toggle; test on this host would require the repo's hand and a reboot, out of scope for the dossier |
| EAC actually reads HVCI state | **byte-verified elsewhere** | see `ABDLL_EXPORT_DISASM.md`, `BDLL_SYSCALL_DYNAMIC_EMU.md` |
| EAC behaves differently under HVCI_ON vs HVCI_OFF | **NOT YET MEASURED** | this is exactly what the capture protocol is for; status flips to byte-verified after the maintainer runs the protocol and `G027_diff_<ts>.md` lands |

---

## 10. Next actions

For the maintainer (in order):
1. Open elevated PowerShell at `./dynamic_capture\`.
2. `.\G027_toggle_hvci.ps1 -Action Status` — note starting HVCI state.
3. `.\G027_capture_run.ps1 -RunLabel <state>` — launch game, play 60s, ENTER.
4. `.\G027_toggle_hvci.ps1 -Action <opposite>` — write backup, print reboot hint.
5. `shutdown /r /t 0` — reboot into opposite HVCI state.
6. `.\G027_toggle_hvci.ps1 -Action Status` — confirm toggle applied.
7. `.\G027_capture_run.ps1 -RunLabel <opposite_state>` — launch game, play 60s, ENTER.
8. `python .\G027_diff_runs.py <first_run_dir> <second_run_dir>` — read verdict.
9. (Optional) `.\G027_toggle_hvci.ps1 -Action Reset` + reboot to restore.

For the next session (consolidation phase):
- Open the resulting `runs\G027_diff_<ts>.md`.
- Transcribe the verdict into `AI_STATE.md` under G027.
- If any signals light up, open the corresponding `eac_modules.csv` and
  `trace.xml` and extract concrete byte evidence for `BYTE_VERIFIED_CLAIMS.md`.
- If the null holds, mark G027 as "closed by behavioral A/B, no delta
  observed" in `AUDIT_2026-12-05_MASTER_GAP_REPORT.md`.
