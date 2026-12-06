# G002 — Fresh adll Live-Dump Recipe

**Gap:** G002 (MASTER_GAP_REPORT) — prove CDN-module ↔ on-disk adll byte equivalence + fresh dump diff.
**Goal:** capture a fresh runtime minidump of the loaded `EasyAntiCheat.packed.dll` ("adll") from the live game process, carve the module region into a flat `SizeOfImage`-long buffer, hash it, and diff it byte-for-byte against the on-disk packed DLL — all in one admin PowerShell session, no debugger attach, no process pause beyond a `PssCaptureSnapshot`.

## Files in this directory

| File | Role |
|---|---|
| `G002_capture_adll_live.ps1` | Driver. Admin check, procdump fetch + Authenticode-verify, target-process wait loop, minidump, SHA256, extractor invocation, diff invocation. |
| `G002_capture_adll_live.bat` | One-click launcher that sets `-ExecutionPolicy Bypass` for the ps1 and forwards all args. |
| `G002_extract_adll_from_dump.py` | Reads the minidump, locates the adll module, carves its `[base_va, base_va + SizeOfImage)` VA range into a flat buffer using `memory_segments_64`, writes `.image.bin` + mapped-mask sidecar + JSON manifest. |
| `G002_diff_adll.py` | Rebuilds the on-disk DLL as a virtual image (headers + section VA slots), diffs it byte-for-byte against `.image.bin`, groups differences by section, prints first N differing bytes with RVA + VA. |
| `tools/procdump64.exe` | Auto-fetched from `https://download.sysinternals.com/files/Procdump.zip`. Microsoft-signed; Authenticode is the trust anchor (no fixed sha256 — Sysinternals re-signs on every release). |
| `capture.log` | Append-only session log, timestamped. |

## Outputs (per run)

All under `C:\Users\user\Downloads\eac\dynamic_capture\`, timestamped `YYYYMMDD_HHMMSS`:

| Output | Content |
|---|---|
| `adll_live_<stamp>.dmp` | procdump full-memory minidump (`-ma -r`). Expect 1-4 GB for Fortnite. |
| `adll_live_<stamp>.image.bin` | Flat `SizeOfImage` bytes (0x22fd000 for current rev). Addressable by RVA from byte 0. |
| `adll_live_<stamp>.image.bin.mask` | Same-length sidecar; `1` byte = mapped from real memory, `0` = placeholder for unmapped page. |
| `adll_live_<stamp>.manifest.json` | SHA256 of dump + image, procdump sha256, base_va, timestamp, section table, coverage ratio. |
| `adll_live_<stamp>.diff.txt` | Diff report: bytes compared, per-section counts, first N differing bytes with VA + section. |
| `procdump_<stamp>.stdout.log` / `.stderr.log` | procdump's own output. |

## Prerequisites

- **Admin shell.** procdump needs `SeDebugPrivilege` to open a protected process with `PROCESS_DUP_HANDLE`. If the game is running with the EAC kernel-mode protector active, even admin may be refused — see "Known limitations" below.
- **Python 3.11** at `C:\Program Files\Python311\python.exe` (or the first `python` on PATH). Packages: `pefile`, `minidump`.
- **PowerShell 5.1+** (ships with Windows 10/11).
- **Internet access** only for the one-time procdump fetch. After that, no network calls.
- **Game must be running** when the script fires, or will be started within `-TimeoutSec` (default 600).

Preflight check (manual):
```powershell
python -c "import pefile, minidump; print('ok')"
```

## How to run

### Simplest path
Right-click `G002_capture_adll_live.bat` -> **Run as administrator**, with Fortnite (or the EOS SDK sample) launched.

### PowerShell, defaults
```powershell
# from an elevated PowerShell
Set-Location C:\Users\user\Downloads\eac\dynamic_capture
.\G002_capture_adll_live.ps1
```

### PowerShell, custom targets
```powershell
.\G002_capture_adll_live.ps1 `
  -ProcessNames 'FortniteClient-Win64-Shipping.exe','EOSSDK-Win64-Shipping.exe' `
  -ModuleName 'EasyAntiCheat.packed.dll' `
  -OnDiskReference 'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll' `
  -TimeoutSec 1200
```

### DryRun (preflight only, no dump)
```powershell
.\G002_capture_adll_live.ps1 -DryRun
```

### Skip the diff step (just capture + carve)
```powershell
.\G002_capture_adll_live.ps1 -SkipDiff
```

### Re-run the diff later on an existing image
```powershell
python .\G002_diff_adll.py `
  --disk "C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll" `
  --live .\adll_live_20261205_120000.image.bin `
  --out  .\adll_live_20261205_120000.diff.txt `
  --max-report 256
```

### Re-run extraction later on an existing dump
```powershell
python .\G002_extract_adll_from_dump.py `
  --dump     .\adll_live_20261205_120000.dmp `
  --module   EasyAntiCheat.packed.dll `
  --out      .\adll_live_20261205_120000.image.bin `
  --manifest .\adll_live_20261205_120000.manifest.json
```

## Expected timing

| Phase | Typical | Notes |
|---|---|---|
| Admin + python preflight | <1 s | |
| procdump fetch + Authenticode verify | 5-15 s | One-time; cached in `./tools/`. |
| Wait for target process | 0 s to `-TimeoutSec` | Depends on when you launch the game. |
| procdump `-ma -r` | 2-30 s for 1-4 GB | Reflected snapshot — target stays live. |
| Extract + hash image | 1-5 s | 36.7 MB flat buffer. |
| Diff vs on-disk | 1-3 s | Full compare, chunked 4 KB. |

Total run: typically under **1 minute** once the game is up. Verified end-to-end against `C:\Users\user\Downloads\eac\tools\dumps\adll_loaded.dmp` (78 MB existing dump): extractor identified the adll at base `0x7ffd94a80000`, carved `0x22fd000` bytes, 100% mapped, image sha256 `8c13b31b2e3d76b5924e4284e6ba91f4e231fff7f4b8ee171397e257eb5cfa18`; diff against on-disk `(1).dll` surfaced 25,727 differing bytes grouped as `.data=12863`, `.rdata=12550`, `header_or_gap=314` (ImageBase ASLR patch at RVA 0xaa + inter-section 0xCC padding + runtime IAT fill-in).

## Irreversible risks

**None.** The script is read-only against the target process:

- `procdump -ma -r` uses `PssCaptureSnapshot` (undocumented but stable API) to make a cloned handle without touching the target's control flow. No code injection. No debugger attach. No thread suspend beyond the snapshot window (microseconds).
- The extractor and diff are pure disk reads.
- The only filesystem writes land under `C:\Users\user\Downloads\eac\dynamic_capture\`.
- The only network call is the one-time procdump zip download from `download.sysinternals.com` — Authenticode-verified Microsoft binary.
- **No reversal step is needed.** If a run fails partway, just delete the `adll_live_<stamp>.*` artifacts under `dynamic_capture\` and re-run.

To roll back the whole dynamic_capture directory to pristine:
```powershell
Remove-Item -Recurse -Force C:\Users\user\Downloads\eac\dynamic_capture\adll_live_*
Remove-Item -Recurse -Force C:\Users\user\Downloads\eac\dynamic_capture\procdump_*
Remove-Item         -Force C:\Users\user\Downloads\eac\dynamic_capture\capture.log
# optionally
Remove-Item -Recurse -Force C:\Users\user\Downloads\eac\dynamic_capture\tools
```

## Known limitations (be honest, not cute)

1. **EAC kernel protection may refuse the OpenProcess.** When the kernel driver `EasyAntiCheat_EOS.sys` is active and the target process is the protected game, `procdump` may fail with `ERROR_ACCESS_DENIED`. Mitigations, in order of least-to-most invasive:
   - Capture the **EOSSDK side** (`EOSSDK-Win64-Shipping.exe` or `EasyAntiCheat_EOS.exe`), where adll is also mapped and the process is NOT protected.
   - Capture **before EAC installs its protection**, during the brief window between game-exe launch and EAC kernel hook. On Fortnite this is <~500 ms; the script polls fast enough to catch it if started first.
   - WinDbg kernel-attached capture via `.dump /ma` from a remote kernel debugger over KDNET.
2. **ASLR rewrites ImageBase in the live PE header.** The carved image's `OptionalHeader.ImageBase` will be the runtime base (e.g. `0x7ffd94a80000`), NOT the disk-preferred `0x180000000`. The diff reports this as a 4-byte difference at RVA `0xaa`. That's expected, not drift.
3. **.data, .rdata, headers will differ.** Runtime populates IAT, GS cookie, TLS slots, atom tables, VMProtect scratch regions, etc. The diff tool groups differences by section so you can quickly separate "expected runtime state" from "mystery drift." A `>1 MB` diff in `.text` is drift worth investigating; `~25 KB` across `.data` + `.rdata` is normal.
4. **Non-mapped pages become zeroes.** Sparse `.data` regions that the loader reserved but the process never touched aren't in the dump. The extractor zero-fills them and marks them `0` in the `.mask`. By default the diff skips those bytes so comparisons stay meaningful. Pass `--include-unmapped` if you want the raw count.
5. **The "(1)" in the on-disk filename** is a browser download artifact. The script reads it verbatim as the diff reference. If you rename, pass `-OnDiskReference <new-path>`.
6. **Procdump version drift.** Microsoft signs every release; Authenticode is checked, not a fixed sha256. The script records the sha256 in the manifest for your own audit trail.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | Success. |
| 2 | Not elevated. |
| 3 | Python not found. |
| 4 | Python preflight failed (missing `pefile` or `minidump`). |
| 5 | procdump fetch failed. |
| 6 | procdump Authenticode did not resolve to Microsoft. |
| 7 | Target process did not appear within `-TimeoutSec`. |
| 8 | procdump itself returned non-zero. |
| 9 | procdump reported success but dump file missing. |
| 10 | Extractor exited non-zero. |
| diff: 0 | Image and disk match within mapped bytes. |
| diff: 1 | At least one byte differs or lengths mismatch (expected; see "Known limitations" item 3). |
| diff: 2 | Input file missing. |

## Verification done

- `python G002_extract_adll_from_dump.py --help` -> exit 0, args parse.
- `python G002_diff_adll.py --help` -> exit 0, args parse.
- Synth self-diff: rebuild on-disk as virtual image, feed to diff as `--live` -> **0 differences, exit 0**, confirms RVA-mapping path is correct.
- End-to-end extract against existing `tools/dumps/adll_loaded.dmp` -> **100% module coverage, 7 sections match on-disk layout, image sha256 recorded**.
- End-to-end diff of that extracted image vs on-disk `(1).dll` -> **25,727 bytes differ, correctly bucketed by section**, confirming the diff path and section attribution.

## What the recipe does NOT do (scope)

- Does not unpack VMProtect at runtime — see `ADLL_VM_*.md` dossiers for that line of work.
- Does not dump adll from the kernel via a driver — dumps come from userland procdump.
- Does not diff against the CDN-pulled canonical `EasyAntiCheat.packed.dll` — that's a one-pass extension, feed its path via `-OnDiskReference`.
- Does not resolve runtime IATs, TLS, or data relocs — the carved image is the raw loader state.
