# G006 - Identify the PE input module parsed by IOCTL `0x22E047`

Status: **harness shipped; runtime closure requires an active game session**
Classification: `dynamic-trace, requires-execution`
Driver target: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys` (AMD64, ImageBase `0x140000000`)
Containing function: `0x1400CC694`; parser VA: `0x1400CC729` (RVA `0xCC729`, file offset `0xCBB29`)

---

## 1. Why this gap exists (byte-verified context)

The containing native function starts at `0x1400CC694`. It combines RCX/RDX
into an opaque resolver/key input, derives a 64-bit key, prezeros both output
qwords, and invokes an indirect resolver through runtime-encoded global
`0x140315038`. At parser label `0x1400CC729`, RAX is that resolver's nonzero
return, **not a proven direct caller-supplied image base**. R8 and stack
argument 5 form the exact section-name qword; R9 and stack argument 6 are the
size/address outputs.

The parser checks DOS/NT signatures, reads `e_lfanew`, NumberOfSections, and
SizeOfOptionalHeader, then walks 0x28-byte section entries. It skips zero
VirtualAddress/VirtualSize entries and compares all eight Name bytes. Controlled
Unicorn execution passes 11/11 cases. The authoritative ABI and formulas are in
`IOCTL_22E047_WALKER.md`; the older IRP-struct inference was retracted.

**The resolver target, actual module, natural caller, and section name are not
recoverable from the static parser body.** Closing this gap requires same-epoch
runtime state and a genuine invocation, not a fabricated input-struct offset.

---

## 2. Approach

ETW capture via `logman` of two providers covers it without any kernel
instrumentation:

- `Microsoft-Windows-Kernel-File` ({`EDD08927-9CC4-4E65-B970-C2560FB5C289`})
  at keyword `0x3FF` gives every file create/map by every PID.
- `Microsoft-Windows-Kernel-Process` ({`22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716`})
  at keyword `0x50` (`PROCESS | IMAGE`) gives process starts and image
  loads.

With both streams timestamp-joined:

1. Find processes whose image name matches an EAC hint (`EasyAntiCheat_EOS.exe`,
   `EACService`, `eac_usermode_*`, etc.).
2. Enumerate every PE those processes load *or* open.
3. Rank by: image-load-in-EAC (+3), file-open-in-EAC (+2), image-load-in-game-client (+1),
   generic-OS-module (-2).

The ranked top-5 is the input-module candidate set. Final byte verification
is a `pefile` walk of each candidate's `IMAGE_SECTION_HEADER` table to
confirm one of its 8-byte section names matches an `rdi` value observed
in a kernel-side hook (optional WinDbg path).

---

## 3. Harness shipped

Under `C:\Users\user\Downloads\eac\dynamic_capture\`:

| File                             | Role                                             |
|----------------------------------|--------------------------------------------------|
| `G006_capture.bat`               | one-click elevated launcher                      |
| `G006_capture_etw.ps1`           | main: logman start, prompt, wait, stop, tracerpt |
| `G006_postprocess.py`            | parse tracerpt XML, rank candidates              |
| `G006_windbg_handler_bp.txt`     | optional kernel bp for direct identification     |
| `G006_README.md`                 | full operating docs + reversibility notes        |

All scripts write only under `dynamic_capture\captures\run_<ts>\`.
No network calls. No persistent system changes. ETW sessions are
`-ets`-mode (direct ETW, no saved perfmon collector set).

---

## 4. Procedure for closure (what runs when)

1. Right-click `G006_capture.bat` -> Run as administrator.
2. Wait for "Launch the game NOW" prompt.
3. Launch target game.
4. Press Enter in the console once the game window appears.
5. Wait default 180 s (overridable with `-DurationSeconds`).
6. Harness auto-stops sessions, decodes via `tracerpt`, runs
   `G006_postprocess.py`, writes `ranked_candidates.md`.
7. Human (Sam) reads `ranked_candidates.md`, picks the top candidate,
   runs the `pefile` check documented in `G006_README.md` §"Verification
   checklist".
8. Promote finding from `inferred` to `byte-verified` once the section
   name observed via WinDbg matches the candidate's PE section table.

---

## 5. Current state

| Item                                           | State           |
|------------------------------------------------|-----------------|
| Handler identified at `0x1400CC729`            | byte-verified (§4.8 of `DETECTION_ioctl_semantics.md`) |
| Handler semantics (MZ/PE check + section walk) | byte-verified   |
| IOCTL input-struct minimum size (64 B, `[+0x3C]` touched) | byte-verified (`DRIVER_IOCTL_HANDLER_STRUCTS.md` line 269) |
| Identity of input module at `rax`              | **unknown**; requires dynamic capture |
| Dynamic-capture harness                        | **shipped**     |
| Post-process + ranking                         | **shipped**     |
| Runtime capture performed on live game         | **not yet run** (requires an active game session - cannot be done from this static-analysis session) |

---

## 6. Hypotheses, ranked by plausibility (inferred, pre-capture)

Each of these will produce a different `ranked_candidates.md` top row.
The capture will decide which (if any) is correct. All of these are
*inferred* until the capture closes the loop.

1. **`EasyAntiCheat_EOS.sys`** - the driver anchoring its own
   `.text`/`.pdata` for self-integrity. Supported by the handler
   living at a fixed RVA that scans PE section tables; a self-anchor
   pass is cheap and common.
2. **`eac_usermode_<nonce>.dll`** - the rotating user-mode stub that
   the driver would want to verify against its expected layout.
   Supported by the rotation infrastructure already observed
   (seven stubs enumerated at `C:\Windows\System32\` in the current
   session).
3. **Game executable** (e.g. `FortniteClient-Win64-Shipping.exe`) -
   driver scanning the host process to locate `.text` for runtime
   signature matching. Supported by the 24-rule signature DB
   (G004) living in `.rdata 0x1402dd020..0x140312850`.
4. **`EOSSDK-Win64-Shipping.dll`** - the SDK proper, as a known
   fixed-footprint module that EAC can baseline. Weakest of the four:
   less reason to walk SECTION_HEADERS vs just reading the IAT.

The ETW capture will distinguish these by proximity: whichever PE
appears in both an EAC image-load and a game-side image-load within
the same ~500 ms around the first `0x22E047` event (if combined with
the WinDbg path) is the answer.

---

## 7. Dependencies

- `dynamic_capture\G006_capture_etw.ps1` (PowerShell 5+, ships with Win 10/11)
- `C:\Windows\System32\logman.exe` (Win 10/11 built-in)
- `C:\Windows\System32\tracerpt.exe` (Win 10/11 built-in)
- Python 3.8+ for `G006_postprocess.py` (stdlib only)
- Administrator elevation (ETW gate)
- A running, EAC-protected game session

No third-party installs required. No SHA256 to verify (all tools
are OS components). No downloads.

---

## 8. Confidence

- Handler is the PE-walker: **byte-verified**
- Input is a PE image: **byte-verified** (MZ+PE probes dereference `[rax]`)
- Specific identity of the PE: **unverified** (harness built, capture pending)

Promote §6 hypotheses only once the harness output in
`dynamic_capture\captures\run_<ts>\ranked_candidates.md` shows a
pefile-confirmed section name matching a WinDbg-observed `rdi`.
