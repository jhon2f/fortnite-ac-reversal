# EAC Live Capture Runbook

Goal: run EAC/Fortnite once, capture decrypted/runtime-resolved modules, then feed the dumps back into the existing static analysis pipeline to finish the dossier.

## Files

| script | what it does |
|---|---|
| `00-preflight-check.ps1` | Verify tools, hashes, Python deps, and execution policy before you start. |
| `01-setup-wer.ps1` | Configure Windows Error Reporting LocalDumps so any EAC/Fortnite crash produces a full memory dump. |
| `02-launch-and-dump.ps1` | Launch Fortnite, wait for EAC processes, run `pe-sieve64.exe` + `hollows_hunter64.exe` on each. |
| `03-dump-kernel.ps1` | Dump the EAC kernel driver from live memory via MemProcFS (fast) or trigger a controlled crash dump (cleaner). |
| `04-process-and-resume.ps1` | Carve dumped images, run `direct_dump_adll.py`, then resume `scale_devirt.py` for all binaries. |
| `05-start-etw-trace.ps1` | Start built-in WPR/ETW trace for file/registry/process/thread/image activity. |
| `06-start-network-trace.ps1` | Start built-in netsh packet capture. |
| `07-stop-traces.ps1` | Stop WPR and netsh traces. |
| `08-parse-traces.ps1` | Convert ETL captures to text/cap for analysis. |
| `09-capture-full-session.ps1` | One-script runtime capture: starts ETW + netsh, launches Fortnite, waits, stops, parses. |

## Verified facts

- `EasyAntiCheat_EOS.sys` and `EasyAntiCheat_EOS.exe` on disk **match** the installed versions in `C:\Program Files (x86)\EasyAntiCheat_EOS\` (SHA-256 verified). Runtime dumps of the driver/svc will align with your existing static VAs.
- `EasyAntiCheat_EOS.dll` (bdll) and the packed a.dll are **downloaded at runtime**; their hashes may or may not match the files in `Downloads\eac`. The scripts compare and swap them only if found.
- Python deps `pefile`, `capstone`, and `triton` are importable on this machine.

## Known blockers and mitigations

1. **HyperDbg is detected by EAC** — do not use it. The HyperDbg driver is signature-scanned. [Source](https://www.unknowncheats.me/forum/anti-cheat-research/700521-hyperdbg-driver-detected-eac.html)
2. **WinDbg local kernel debugging** is disabled by default and EAC can see `KdDebuggerEnabled`; avoid local KD.
3. **MemProcFS** may be flagged by EDR-style telemetry but is passive memory forensics; EAC itself does not consistently block it. If it causes a kick, fall back to the crash-dump method.
4. **PE-sieve / Hollows Hunter** are user-mode tools. EAC can detect opened handles to the game process. To reduce detection:
   - Run them as soon as EAC processes appear, before full anti-cheat initialization completes.
   - Use `/dir` and `/quiet` and exit quickly.
   - If kicked, the dumps already on disk are still valid.
5. **Account ban risk** — use a throwaway Epic account. Running memory-dump tools against a live EAC-protected game is a detectable integrity violation.
6. **PowerShell execution policy** — scripts require admin elevation (`#Requires -RunAsAdministrator`). If execution policy blocks them, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` from an admin shell.

## Recommended order

Open an **elevated PowerShell** in `C:\Users\user\Downloads\eac`:

```powershell
# 0. Verify everything is ready
.\runbook\00-preflight-check.ps1

# 1. Configure crash dumps
.\runbook\01-setup-wer.ps1

# 2. Launch Fortnite and dump user-mode modules
.\runbook\02-launch-and-dump.ps1

# 3. Dump kernel driver (choose one)
.\runbook\03-dump-kernel.ps1 -Method MemProcFS   # fast, may be detected
.\runbook\03-dump-kernel.ps1 -Method CrashDump  # clean, requires reboot

# 4. Process and resume scale-devirt
.\runbook\04-process-and-resume.ps1
```

## Expected outputs

- `tools/dumps/` — PE-sieve / Hollows Hunter dumps
- `tools/carved/` — carved PE images from adll .data
- `tools/dumps/driver/` — MemProcFS driver dump
- `C:\CrashDumps\` — WER crash dumps (if using crash-dump method)
- Updated `devirt_chains/*/` with newly completed chains
- Updated `EAC_DETECTION_TO_CHAIN_XREF.md`

## Honest speed note

Runtime dumps resolve the **dynamic blockers** in §35 (dispatcher VAs, IAT slots, FLT registration, API hash→name). They do **not** bypass the remaining ~12,000 VMP chain devirtualizations — that is pure CPU work in Triton. The fastest way through that is still `scale_devirt.py` with as many workers as your machine can hold. Run it in parallel with the live capture, not after it.
