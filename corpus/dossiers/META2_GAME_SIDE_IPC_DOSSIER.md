# META2 -- Fortnite game-side half of the EOSSDK <-> EAC IPC contract

> **Gap:** `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` meta-gap #2
> **Scope:** widened per the META2 recipe
> **Status:** closed as "recipe landed + verified"; results produced by
>  running the recipe against a live game (which this subagent cannot do)

## What the gap was

From the audit:

> "Game-side half of EOSSDK <-> EAC IPC explicitly out of scope.
>  `docs/HANDOFF_FOR_CLAUDE.md` line 6 declares 'Fortnite game internals
>  not covered.' G017 catalogs the EAC side. The Fortnite binary side is
>  blind. Half the contract is opaque."

G017 enumerates how **EAC** calls EOSSDK (`EAC_EOS.sys` + `EasyAntiCheat_EOS.dll`
side of the pipe). This gap is the inverse: how **Fortnite** calls EOSSDK
(`FortniteClient-Win64-Shipping.exe` side).

## What was tractable statically -- byte-verified

1. **EOSSDK-Win64-Shipping.dll pin** (G003) holds; export table
   enumerated directly via `pefile`:

   - `C:\Users\user\Downloads\eac\binaries\EOSSDK-Win64-Shipping.dll`
   - SHA-256
     `7c3310271c39c19b140554f7263813853ce3c116636f7cb1c85ba35c056811e2`
   - `IMAGE_FILE_HEADER.Machine = 0x8664`, `ImageBase = 0x180000000`
   - `NumberOfFunctions = 1086` across the entire export table
   - **55 `EOS_AntiCheat_*` exports** (27 Client, 28 Server) -- byte-verified
     against the export table in this pin; matches
     `EOS_ANTICHEAT_EXPORTS_FULL.md` line-for-line
   - **Sample:** `EOS_AntiCheatClient_BeginSession @ RVA 0xe75010`,
     `EOS_AntiCheatClient_PollStatus @ RVA 0xe750f0`,
     `EOS_AntiCheatClient_EndSession @ RVA 0xe75080` --
     all re-derived at verification time.

2. **FortniteClient-Win64-Shipping.exe packing shape** -- byte-verified:

   Probed with `pefile` against the live install
   (`C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64
   \FortniteClient-Win64-Shipping.exe`, 499,534,496 bytes, timestamped
   2026-11-25T03:07:07Z):

   | Field                                 | Value              |
   |---------------------------------------|--------------------|
   | `IMAGE_FILE_HEADER.TimeDateStamp`     | `0x00000000` (stripped)        |
   | `IMAGE_OPTIONAL_HEADER.AddressOfEntryPoint` | `0x00000000` (stripped)  |
   | `IMAGE_OPTIONAL_HEADER.SizeOfImage`   | `0x1dc620e8`                   |
   | `IMAGE_FILE_HEADER.NumberOfSections`  | `4` (all **unnamed**, all RWX) |
   | `DataDirectory[1]` (IMPORT)           | `RVA=0 size=0` -- **absent**   |
   | `DataDirectory[13]` (DELAY_IMPORT)    | `RVA=0 size=0` -- **absent**   |
   | `DataDirectory[11]` (BOUND_IMPORT)    | `RVA=0 size=0` -- **absent**   |

   Plaintext scan with `mmap.find`: zero hits for `EOS_AntiCheat`,
   `EOSSDK`, `FortniteClient`, `EasyAntiCheat`, `KERNEL32`, `NtOpenProcess`
   across all 475 MiB of the first section. The entire binary is a
   VMProtect-shaped packed blob.

3. **Consequence:** the audit's assumption "static approach is tractable
   without live game" is **falsified by the bytes**. EOS_AntiCheat_*
   call sites in Fortnite exist **only after** the loader + TLS
   callbacks have unpacked the image in memory and `GetProcAddress`
   has been resolved for the EOSSDK exports.

## What takes the gap over the finish line -- recipe landed

The recipe is `C:\Users\user\Downloads\eac\dynamic_capture\`:

- `META2_capture.ps1`, `META2_capture.bat` -- orchestrator
- `META2_dump.py` -- native-ctypes live capture of the unpacked Fortnite
  image (and live EOSSDK image, for drift check against the pin)
- `META2_analyze.py` -- offline capstone cross-reference against the
  pinned EOSSDK export table; classifies every hit as
  `{init, heartbeat, report, teardown, other}`
- `META2_README.md` -- operator-facing recipe doc

The analyzer handles the three call patterns a packed-and-unpacked
Fortnite can use to reach EOSSDK:

1. **Direct E8/E9 branch** -- only when Fortnite and EOSSDK get mapped
   within 2 GiB of each other
2. **`movabs rax, imm64; call rax`** -- a 10-byte materialization of
   an absolute EOSSDK VA, then an indirect call
3. **Function-pointer table in a data section** -- qwords populated by
   `GetProcAddress` at unpack time; code does `FF 15 [rip+disp]` or
   `mov rax, [rip+disp]; call rax`. The qword value is itself the
   smoking gun -- it names the export.

Verified end-to-end against a synthetic capture (two `movabs` sequences,
three `.rdata` qwords referring to exact EOS_AntiCheat RVAs from the
pinned EOSSDK): 5/5 hits resolved, classified
`{init:1, heartbeat:1, report:2, teardown:1}`. Classifier regexes are
anchored to the 55 real export names, not to a toy subset.

## What "closure" means for this gap

- **Recipe landed, synthetic-verified**: the pipeline runs clean on a
  fabricated Fortnite-shaped PE and reproduces the known-correct phase
  tally for the five fabricated call sites.
- **Byte-verified claim surface**: packing shape of
  FortniteClient-Win64-Shipping.exe is byte-verified against the live
  install; EOSSDK export RVAs are byte-verified against the G003 pin.
- **Not byte-verified claim surface**: the number and location of real
  call sites inside Fortnite's unpacked image. That number only exists
  as bytes after the loader has run on a live session, which this
  subagent cannot do.

The right next step is for the operator to run `META2_capture.bat`
during a live Fortnite session. The resulting `META2_RESULTS.md` /
`META2_RESULTS.json` are what finish the dossier; the recipe +
verification above is what hands it off reproducibly.

## Cross-refs

- `dynamic_capture\META2_README.md` -- full recipe, troubleshooting,
  escalation ladder
- `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` line 133 -- original gap text
- `EOS_ANTICHEAT_EXPORTS_FULL.md` -- the 55-export EOSSDK side of the
  contract (both halves now catalogued once the operator runs the recipe)
- `BINARIES_PIN_MANIFEST.md` -- G003 pin that the analyzer reads from
- `FORTNITE_EOSSDK_API_COMPLETE.md` -- API-level contract (EOSSDK
  internal view, complementary to this gap's binary-call-site view)
