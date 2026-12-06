# G006 - ETW capture harness for IOCTL 0x22E047 PE-walker

**Gap:** Which PE module does the byte-confirmed PE section-header walker at
`EasyAntiCheat_EOS+0xCC729` (IOCTL `0x22E047`) parse?

**Why static reverse cannot answer it:** the module pointer comes from the
IOCTL `InputBuffer` at runtime; the handler just dereferences `[rax+0x3C]`
as `e_lfanew`. The *static* `.sys` tells us the handler's semantics (MZ/PE
check + section walk with `rdi = 8-byte section name`); it does not tell us
what the user-mode caller passes in.

Byte-verified handler constants (see
`..\DETECTION_ioctl_semantics.md` §4.8):

- MZ probe: `(r14d * 0xFFFF881E) XOR [rax] == 0x823`
- PE probe: `(r14d * 0x6D5B7E48) XOR [[rax+0x3C] + rax] == 0xE03AA258`
- Section-header stride `0x28`, name compare at `[rdx+0] vs rdi`.

---

## What this harness captures

Two ETW sessions started via `logman -ets`:

| Session         | Provider (manifest-based)                    | GUID                                      | Keyword  | Why                                               |
|-----------------|----------------------------------------------|-------------------------------------------|---------:|---------------------------------------------------|
| `EAC_G006_File` | `Microsoft-Windows-Kernel-File`              | `{EDD08927-9CC4-4E65-B970-C2560FB5C289}`  | `0x3FF`  | every FileCreate / FileRead / MapFile, per-PID    |
| `EAC_G006_Proc` | `Microsoft-Windows-Kernel-Process`           | `{22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}`  | `0x50`   | ProcessStart, ImageLoad for all PIDs              |

Together they give us a timestamped join:
`(process start, loaded PE images, opened PE files) -> (PID, module path)`.
After the game runs, we filter for processes matching EAC hints
(`EasyAntiCheat_EOS.exe`, `EACService`, `eac_*`, etc.) and processes that
loaded the user-mode stub (`eac_usermode_<nonce>.dll`), then rank every PE
either loaded or opened by them.

The byte-verified handler constants above tell us what the PE looks like
once we *have* a candidate; the ETW join tells us which PE the EAC
process-side actually touches in the window around game start.

---

## Files

```
dynamic_capture\
    G006_capture.bat               <- one-click launcher (admin)
    G006_capture_etw.ps1           <- main capture script
    G006_postprocess.py            <- XML -> ranked_candidates.md
    G006_windbg_handler_bp.txt     <- optional kernel bp (needs KD attach)
    G006_README.md                 <- this file
    captures\
        run_<yyyyMMdd_HHmmss>\
            baseline.txt           <- tasklist / driverquery / sc query snapshot
            stub_snapshot.csv      <- eac_usermode_*.dll current set + SHA256
            kernel_file.etl        <- raw ETW (binary)
            kernel_proc.etl
            kernel_file.xml        <- tracerpt decoded
            kernel_proc.xml
            events_summary.json    <- counts + top 50
            ranked_candidates.md   <- the answer surface
            capture_meta.json      <- run metadata
```

---

## Prerequisites

1. **Elevation.** ETW kernel providers require Administrator. The `.bat`
   checks `net session` and refuses to continue unelevated.
2. **Python 3.8+ on `PATH`.** Stdlib only. If `python`/`py`/`python3` is
   absent the `.ps1` still captures and converts to XML; just run
   `python G006_postprocess.py --capture-dir <run_dir>` later.
3. **`tracerpt.exe`** is `%SystemRoot%\System32\tracerpt.exe` and ships
   with Windows. No download.
4. **`logman.exe`** likewise.
5. **Game installed and launchable.** The driver only loads during an
   actual game session, and `0x22E047` traffic only fires while the game
   is running.
6. **Which phase:** start the capture BEFORE launching the game, then
   press Enter once you click Launch. The default 180-second window
   should cover from first splash through main-menu idle, which is when
   the service initializes and fires its early probes.

No third-party downloads. No kernel driver install. No `bcdedit` change
(unless you choose to use the optional WinDbg path - see below).

---

## How to run

### One-click

1. **Right-click `G006_capture.bat` -> "Run as administrator".**
2. Wait for "Launch the game NOW" prompt.
3. Start your game (the one you want traced).
4. Once the game window is up (past the EAC splash), switch back to the
   console and press **Enter**. The clock starts here.
5. Wait ~3 minutes. The script prints progress every 15 s.
6. When it finishes, it prints paths to the ETLs, the decoded XMLs, and
   `ranked_candidates.md`. Open that `.md` file.

### From an already-elevated PowerShell

```powershell
cd C:\Users\user\Downloads\eac\dynamic_capture
.\G006_capture_etw.ps1
# or with a longer window:
.\G006_capture_etw.ps1 -DurationSeconds 300
# or to skip the auto-postprocess (and run it manually later):
.\G006_capture_etw.ps1 -SkipPostProcess
python .\G006_postprocess.py --capture-dir .\captures\run_<ts>\
```

---

## Timing

| Phase                          | Wall time           |
|--------------------------------|---------------------|
| Baseline snapshot              | ~5 s                |
| Session start                  | <1 s                |
| User-controlled capture window | `-DurationSeconds` (180 s default) |
| Session stop + flush           | ~1 s                |
| `tracerpt` ETL -> XML          | 10-120 s depending on volume |
| Python post-process            | 5-30 s              |

Total end-to-end at defaults: **~4 minutes** of your time, most of it the
capture window itself.

---

## Output you will read

`captures\run_<ts>\ranked_candidates.md` is the answer surface. It
contains:

- **Session summary** - counts of events seen.
- **Suspected EAC processes** - PIDs whose image name matches an EAC
  hint, with start/stop times. If empty, the capture window missed the
  service; retry.
- **Client processes** - PIDs that loaded `eac_usermode_<nonce>.dll` or
  `EasyAntiCheat_EOS.dll` - these are the game clients.
- **Ranked PE-module candidates** - the heart of the report. Modules
  with the highest score are the most likely IOCTL `0x22E047` inputs.
- **Top candidate detail** - per-PID evidence rows with timestamps so
  you can correlate against the WinDbg kernel-bp log (if you ran that
  path).
- **Interpretation guide** - how to turn the ranked list into a
  byte-verified answer with `pefile`.

The ranked list is a *starting set*, not a proof. Once you have a top
candidate, `pefile` it against the handler's section-name key: open the
module, enumerate its `IMAGE_SECTION_HEADER` table, and confirm one of
its names (first 8 bytes) matches an `rdi` value observed in the WinDbg
hook. That closes the loop byte-verified.

---

## Optional: WinDbg kernel breakpoint (the close-the-loop step)

If you have kernel debugging set up (second machine or a test VM with
`bcdedit /debug on` and a KD transport), use
`G006_windbg_handler_bp.txt` to log every `0x22E047` handler invocation
with its `rax` (PE base) and `rdi` (section name). That gives you the
module identity directly, without needing to rank by proxy.

Steps:

1. Boot the target (VM) with KD enabled.
2. On host, start WinDbg (x64), `File -> Kernel Debug`, pick transport.
3. `Ctrl+Break` to break into kernel.
4. `$<C:\Users\user\Downloads\eac\dynamic_capture\G006_windbg_handler_bp.txt`
5. `g` (already in the script; redundant `g` is harmless).
6. Launch the game on the target. Every IOCTL `0x22E047` call prints a
   block to the WinDbg command window; `lm a @rax` names the module.
7. When you're done, `bc *` to clear breakpoints, `.logclose`, resume.

This path is OPTIONAL. ETW alone will identify the candidate strongly
enough to hand off to a `pefile` byte-verification step.

---

## Irreversible risks: NONE

Everything this harness does is session-scoped and transient:

- ETW sessions are created with `logman start -ets` (direct ETW mode,
  no perfmon data collector set is saved) and torn down with
  `logman stop -ets`. If the script crashes between start and stop,
  rerunning it stops any stale `EAC_G006_*` sessions first; or do it
  manually:

  ```powershell
  logman stop EAC_G006_File -ets
  logman stop EAC_G006_Proc -ets
  ```

- Nothing in the script writes to the registry, installs a driver,
  changes BCD, toggles test-signing, or modifies any system binary.
- All captured artifacts land under
  `C:\Users\user\Downloads\eac\dynamic_capture\captures\run_<ts>\`
  and nowhere else. Delete that folder to clean up.
- The WinDbg path (optional) requires `bcdedit /debug on` on a target
  machine. That IS a persistent BCD edit. Undo with
  `bcdedit /debug off`. Not touched unless you choose to use it.
- No telemetry, no network calls, no uploads. `logman`, `tracerpt`,
  `tasklist`, `driverquery`, `sc.exe` are all local system tools.

---

## If something goes wrong

### "logman: Error: Access is denied."

Not elevated. Close the console and reopen elevated, or use
`G006_capture.bat` (which gatekeeps).

### "logman: Error: The instance name passed was not recognized as valid"

A session with that name is already running from a prior crashed run.
The script auto-stops stale sessions at startup, but if you see this
when running manually:

```powershell
logman stop EAC_G006_File -ets
logman stop EAC_G006_Proc -ets
```

### `tracerpt` prints "Events lost: N > 0"

The capture dropped events under buffer pressure. Rerun with a smaller
`-DurationSeconds`, or close heavy I/O-generating apps before capture.
Buffer count is already `-nb 64 128 -bs 1024` (64-128 x 1 MB = ~64-128 MB
of ring), which handles typical desktop loads.

### `ranked_candidates.md` has zero candidates

Causes:

1. Capture window ended before the game loaded EAC.
   -> Rerun with `-DurationSeconds 600` and press Enter immediately
   after you click Launch (not after EAC splash disappears).
2. The game never actually called `0x22E047` in the window
   (most titles fire it early, though).
   -> Try a longer window, or play a round to trigger mid-session
   scans.
3. `tracerpt` dropped under load.
   -> See buffer note above.

### Python not found

The ETL -> XML conversion still succeeded. Install Python 3.8+ or run
the post-processor manually from another machine with
`--capture-dir <path>`.

---

## Verification checklist (treat the ranked list as inferred, not
byte-verified, until you do this)

1. Pick the top candidate from `ranked_candidates.md`.
2. Compute its SHA256: `Get-FileHash <path> -Algorithm SHA256`.
3. Open it in Python:

   ```python
   import pefile
   pe = pefile.PE(r'<path>', fast_load=True)
   for s in pe.sections:
       print(hex(s.VirtualAddress), hex(s.Misc_VirtualSize),
             s.Name.rstrip(b'\x00'))
   ```

4. One of these section names, as 8 raw bytes, must equal an `rdi`
   value observed from the WinDbg hook (or be plausibly generated by
   the caller). `.text`, `.rdata`, `.data`, `.pdata`, `.rsrc` are the
   usual suspects.

5. Only then promote the finding from `inferred` to `byte-verified` in
   whatever dossier consumes this.

---

## Provenance

Capture recipe source: per task `G006` in
`..\AUDIT_2026-12-05_MASTER_GAP_REPORT.md` (line 81).

Handler byte-verification source: `..\DETECTION_ioctl_semantics.md`
§4.8 (lines 203-244) and `..\DRIVER_IOCTL_HANDLER_STRUCTS.md` §
`0x22E047` (lines 244-270).
