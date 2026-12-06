# G005 - Dynamic IOCTL semantics capture (EasyAntiCheat_EOS.sys)

## What this gap is

Static analysis of `EasyAntiCheat_EOS.sys` resolved 14 of 15 IOCTL
handler entry points but only produced byte-verified semantic shapes
for **2** of them (`0x22E047`, `0x22E04B`). The remaining **13** handlers
tail-call into VMP-virtualized dispatch tables after a short entry
stub, so the deep field-access pattern (beyond the first ~0x400 bytes)
is opaque to static disasm.

Source dossier for the 15 handler VAs:
`C:\Users\user\Downloads\eac\DRIVER_IOCTL_HANDLER_STRUCTS.md`

## What this capture does

Attaches `kd.exe` to the target kernel over a net transport, places a
breakpoint on every one of the 14 resolved handler VAs, and for each
hit records:

- IoControlCode, InputBufferLength, OutputBufferLength from the
  `IO_STACK_LOCATION`.
- Type3InputBuffer pointer and up to 512 bytes of its contents (this is
  where the METHOD_NEITHER input buffer lives).
- IRP `UserBuffer` pointer and up to 512 bytes of its contents (this is
  where METHOD_NEITHER output lands).
- The caller's return address (`poi(@rsp)` at entry) - used to
  correlate with the outer dispatcher state.
- The return NTSTATUS (`@rax` at the saved return address, captured by
  arming a one-shot BP at that RA on each entry).

After a capture window (default 15 minutes of normal gameplay), the
parser computes, per IOCTL:

- Per-offset byte-value histograms across all hits of that IOCTL.
- An offset classification: `const` (one value ever seen), `tag`
  (2 - 4 distinct values; dispatch discriminator), `enum-like`
  (< 25% distinct, probably a handle/id), `variable` (dense),
  `unmapped` (all `??`, means the driver read an un-probed user
  pointer).
- A C-struct skeleton that preserves every observed offset with its
  classification.
- A NTSTATUS distribution per IOCTL (tells you which inputs were
  rejected vs. accepted).

Inline IOCTL `0x22E043` is *not* captured by this script because it has
no distinct handler VA (it is a short inline body inside the top-level
`IRP_MJ_DEVICE_CONTROL` dispatch). Setting a BP on the top-level body
would fire on every IOCTL and cannot discriminate 0x22E043 - this one
needs a separate conditional BP on the dispatch's switch arm, which is
out of scope for this capture run.

## Files

| File | Purpose |
|------|---------|
| `G005_handlers.json` | Authoritative handler VA/RVA table (14 entries). |
| `G005_generate_windbg_script.py` | Emits `G005_capture.wdbg` from the JSON. |
| `G005_capture.wdbg` | The kd command script that arms 14 BPs and logs everything (generated artifact; do not edit by hand). |
| `G005_setup_target_debug.ps1` | Target-side: configures net kernel debug on the TARGET machine. Supports `-Mode Revert` to roll back. |
| `G005_attach_capture.ps1` | Host-side: launches kd, attaches to target, loads the capture script, runs for N minutes. |
| `G005_parse_capture.py` | Reads the resulting kd log, aggregates per-IOCTL, emits `G005_summary.{json,md}`. |
| `G005_capture.bat` | One-shot wrapper exposing `setup-target / capture / parse / all / revert`. |
| `G005_README.md` | This file. |
| `G005_debug_key.txt` | Generated when you run `-Mode Net`. The kernel-debug key the host needs to connect. |
| `G005_bcd_backup.bcd` | Generated when you run `-Mode Net`. Full backup of the target's BCD before edits. |
| `G005_capture.log` | kd session log. ~1-50 MiB depending on gameplay length and IOCTL rate. |
| `G005_summary.json` / `G005_summary.md` | Parser output. |

## Prerequisites

### Target machine (where EasyAntiCheat_EOS.sys is loaded)

- **Research VM strongly recommended** - a Hyper-V, VMware, or VBox
  guest with the game and EAC installed. Running kernel debug on your
  daily driver turns off PatchGuard and opens the machine to any
  signed driver load request; don't do that on a production desktop.
- Windows 10 1903+ or Windows 11.
- Admin PowerShell (will be checked by the script).
- `bcdedit` (ships with Windows).

### Host machine (where kd runs)

- **Windows SDK's Debugging Tools for Windows** installed. The script
  auto-locates `kd.exe` at:
    `C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe`
  If missing, install standalone:

  - Via winget (preferred):
    ```
    winget install --id Microsoft.WindowsSDK.10.0.22621 -e
    ```
    Then in the SDK installer select only the "Debugging Tools for
    Windows" feature.
  - Or the full Windows 11 SDK:
    https://developer.microsoft.com/windows/downloads/windows-sdk/

  After install, verify:
    ```
    certutil -hashfile "C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe" SHA256
    ```
  Microsoft does not publish a public SHA256 for kd.exe per-build;
  trust Authenticode instead:
    ```
    Get-AuthenticodeSignature "C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\kd.exe"
    ```
  Expected result: `Valid`, signer "Microsoft Windows".

- **(Optional) LiveKd** from Sysinternals for read-only inspection
  snapshots (does not support execution breakpoints, so it cannot
  perform the capture itself; use for pre-capture driver-state
  inspection only):

    Download: https://download.sysinternals.com/files/LiveKd.zip
    Verify (after download):
    ```
    certutil -hashfile LiveKd.zip SHA256
    ```
    Cross-check with the Sysinternals Live record for the current
    release (hash rotates with releases; Microsoft does not publish a
    pinned SHA256, so always Authenticode-verify the extracted exe):
    ```
    Get-AuthenticodeSignature .\LiveKd.exe
    ```
    Expected: `Valid`, signer "Microsoft Corporation".

- The two machines must be on the same L2 / routable network segment
  for net kernel debug. Firewall on both sides must allow UDP on the
  configured port (default 50000).

## Phase

- Must be run **while EasyAntiCheat_EOS.sys is loaded**, i.e. the game
  process is running (or the `EasyAntiCheat_EOS` service is started
  via `sc start EasyAntiCheat_EOS`; the service alone loads the
  driver on most installs).
- IOCTL traffic is densest during match load/unload and during active
  anti-cheat scans. Allow 10-15 minutes of normal gameplay to hit the
  "100+ invocations per hot handler" target called out in the gap
  recipe. Cold IOCTLs (e.g. 0x22E063, 0x22E06B) may only fire a
  handful of times per session - the parser still extracts partial
  shape even at low hit counts.

## Duration

- Typical end-to-end time: 20 - 30 minutes.
  - 2 min: target setup + reboot.
  - 15 min: capture window.
  - 1 min: parser.
- The target's I/O path is paused while kd is broken in; keep the
  broken-in state brief (set BPs with the script, hit `g`, never
  Ctrl+Break into kd mid-game or the EAC server-side session will
  time out).

## Output destination

Everything lands under `C:\Users\user\Downloads\eac\dynamic_capture\`:

| Artifact | Path |
|----------|------|
| kd log | `G005_capture.log` |
| JSON summary | `G005_summary.json` |
| Markdown summary | `G005_summary.md` |
| BCD backup (target) | `G005_bcd_backup.bcd` |
| Net kernel-debug key (target) | `G005_debug_key.txt` |

Nothing is uploaded, nothing phones home. The scripts never touch the
network except for the kd <-> target debug transport, and never read
or transmit HWID, user-identifying data, or credentials beyond what
ends up in the IOCTL buffers themselves (which is the research goal).

## Irreversible risks

- **None.** Every target-side change is reversible with
  `G005_capture.bat revert` (which calls `G005_setup_target_debug.ps1
  -Mode Revert`). That script:
  - Restores the BCD from `G005_bcd_backup.bcd` if present, else
    issues `bcdedit /debug off`.
  - Does not touch any driver file, registry entry, or system file.
- The one remaining non-reversible-looking step is the **reboot**
  itself, which is required twice (once to enable net kernel debug,
  once to disable it after the revert). Snapshot the VM before the
  first reboot if you want a true one-click undo.
- When kd is attached and broken in, the target kernel is frozen. Do
  not Ctrl+Break during an active match; use the capture window
  mechanism (`-DurationMinutes`) and let the host script detach
  cleanly.

## Walkthrough

1. **On the TARGET (one-time setup, admin PowerShell):**
   ```
   cd C:\Users\user\Downloads\eac\dynamic_capture
   .\G005_capture.bat setup-target
   ```
   Note the printed debug key, then reboot the target.

2. **On the HOST (one-time, admin not required):**
   ```
   cd C:\Users\user\Downloads\eac\dynamic_capture
   python G005_generate_windbg_script.py
   ```
   Generates `G005_capture.wdbg`. Re-run after editing
   `G005_handlers.json`.

3. **On the HOST, with the target rebooted and EAC running:**
   ```
   cd C:\Users\user\Downloads\eac\dynamic_capture
   .\G005_capture.bat capture
   ```
   This launches kd, attaches to the target over net, loads the
   breakpoint script, runs for 15 minutes, then terminates kd. During
   those 15 minutes, play the game normally.

4. **On the HOST, after the capture window:**
   ```
   .\G005_capture.bat parse
   ```
   Produces `G005_summary.json` and `G005_summary.md`.

5. **On the TARGET (when done researching):**
   ```
   .\G005_capture.bat revert
   ```
   Restores the BCD, then reboot once more to drop kernel-debug mode.

## How the capture encodes a struct shape

For each IOCTL, the parser does three things with each observed input
byte-offset across all hits:

- **Constant-folding**: if offset N has the same byte value across
  every hit, it is tagged `const`. Common for reserved/padding fields
  or protocol magic bytes.
- **Tag detection**: if offset N holds 2 - 4 distinct values over the
  capture window, it is tagged `tag`. These are the discriminator
  bytes the driver uses to route the IOCTL to a sub-handler (the
  static `cmp [rdx+0x8], 0x0` sites in the dossier are examples;
  those are byte-confirmed by dynamic observation when they surface
  as `tag` offsets here).
- **Width inference**: four consecutive variable-byte offsets with
  correlated change rates suggest a `uint32_t`; eight suggest a
  `uint64_t` or pointer. The parser does not do width-coalescing
  automatically; the Markdown skeleton lists per-byte observations
  and human review picks the right width. Future improvement:
  autocorrelation across adjacent offsets to emit widened fields.

## Mapping back to the static dossier

For the 2 handlers already byte-confirmed statically
(`0x22E047`, `0x22E04B`), the dynamic capture serves as a cross-check:
the `tag` offsets from this run must match the static `cmp` sites in
`DRIVER_IOCTL_HANDLER_STRUCTS.md`. Any mismatch invalidates both
findings and requires re-analysis.

For the 13 handlers whose static disasm only reached a short entry
stub, the dynamic capture is the primary source of shape information
and the parser's output is the ground-truth annotation that the
`DRIVER_IOCTL_HANDLER_STRUCTS.md` table will be updated against
during consolidation.

## Assumptions (flagged for later verification)

- **Calling convention: RCX=PIRP, RDX=PIO_STACK_LOCATION.** This
  matches the static dossier's reads (`[rcx+0xB8]`, `[rcx+0x70]`,
  IoStack-shape reads off rdx). If the live capture shows zero valid
  Type3InputBuffer pointers, swap `@rcx` and `@rdx` in
  `G005_generate_windbg_script.py:mk_bp` and regenerate.
  (`// ASSUME:` marker.)
- **IRP layout: x64 Windows 10 build.** `UserBuffer` at `IRP+0x70`,
  `CurrentStackLocation` at `IRP+0xB8`. These are stable across
  current Win10/11 builds but change on legacy Win7/8.
- **IoStack.Parameters.DeviceIoControl layout.** `OutputBufferLength
  +0x08`, `InputBufferLength +0x10`, `IoControlCode +0x18`,
  `Type3InputBuffer +0x20`. Same stability window as the IRP layout.
- **Return-address capture via one-shot BP at `poi(@rsp)`**. Works
  for the normal return path. If the handler tail-jumps into a VMP
  dispatcher that never returns to the saved RA (e.g. via
  `JmpToVmExit`), the exit line will not fire and the NTSTATUS field
  will be missing from the parser output for that hit. The entry data
  still records.

## Return value

Per the gap recipe, this script addresses G005 by moving 13 handlers
from `inferred (shape bounds only)` to `byte-verified (dynamic
observation)`. After one solid capture window:

- `0x22E047` and `0x22E04B` remain byte-verified (unchanged).
- `0x22E007`, `0x22E00F`, `0x22E017`, `0x22E01B`, `0x22E01F`,
  `0x22E023`, `0x22E04F`, `0x22E053`, `0x22E05B`, `0x22E063`,
  `0x22E067`, `0x22E06B`, plus any one additional discovered during
  the run, become byte-verified at the field level.
- `0x22E043` (inline path) remains unresolved by this script;
  requires the followup G005.1 (conditional-dispatch BP) called out
  in the consolidation report.
