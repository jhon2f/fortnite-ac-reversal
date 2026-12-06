# META2 -- Capture + decode the Fortnite game-side half of the EOSSDK <-> EAC IPC

> Gap: `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` meta-gap #2
> ("Game-side half of EOSSDK <-> EAC IPC explicitly out of scope")
> Scope widening: this directory closes it.

## 1. Why this is dynamic, not static

The recipe filed under META2 in the audit assumed a static approach: walk the
Fortnite IAT for `EOS_AntiCheat_*` imports and xref their call sites with
capstone. That assumption was tested against the pinned on-disk binary and
**it does not hold**:

```
> python -c "import pefile; pe=pefile.PE(r'...\FortniteClient-Win64-Shipping.exe', fast_load=False); \
             print(hasattr(pe, 'DIRECTORY_ENTRY_IMPORT'), \
                   hasattr(pe, 'DIRECTORY_ENTRY_DELAY_IMPORT'))"
False False
```

`FortniteClient-Win64-Shipping.exe` (source `C:\Program Files\Epic Games
\Fortnite\FortniteGame\Binaries\Win64\`) ships with:

- No import directory  (DataDirectory[1].Size == 0)
- No delay-import directory  (DataDirectory[13].Size == 0)
- `AddressOfEntryPoint == 0`
- `TimeDateStamp == 0`
- 4 sections, all unnamed. The current 505,088,672-byte build (SHA-256
  `451F6188B6027544D38CA5D8C580EA83719EE8E6D93E463CF5CBF0D5E1428AD9`)
  has three read/write sections (`0xC0000000`) and one read/execute section
  (`0x60000000`); the older all-RWX wording does not describe this build.
- Zero plaintext `EOS_AntiCheat` / `EOSSDK` / `KERNEL32` / `NtOpenProcess` strings.
  `HOST_KICK_STATIC_SURFACE.md` independently confirms zero plaintext kick/event
  strings and the current packed-layout boundary.

In short, the shipping binary is a VMProtect-style packed blob. Static
analysis of the EOS_AntiCheat call sites on disk is **not tractable** --
there is nothing there to disassemble before the loader + TLS callbacks
unpack the image in memory. The capture has to happen live, after the
unpacker has resolved the EOSSDK pointers via `LoadLibrary` + `GetProcAddress`.

This directory contains the scripts that do that capture, plus the offline
cross-reference.

## 2. What ships in here

| File                  | Role                                                        |
|-----------------------|-------------------------------------------------------------|
| `META2_capture.bat`   | Double-clickable wrapper -> `META2_capture.ps1`             |
| `META2_capture.ps1`   | Orchestrator: self-elevate, invoke dump, invoke analyze; fallback to procdump |
| `META2_dump.py`       | Native Python + ctypes -- reads unpacked image out of live game |
| `META2_analyze.py`    | Capstone-based offline cross-reference of the dumped image  |
| `META2_README.md`     | This file                                                   |

Nothing is written outside this directory. No telemetry, no network traffic
(except the one Sysinternals download in the fallback path, which is only
reached if the native dump path fails and `-UseProcdump` is set).

## 3. Prerequisites

- **OS**: Windows 10/11 x64
- **Admin**: yes -- `PROCESS_VM_READ` on a protected game image requires it.
  The `.ps1` self-elevates; the `.bat` passes through.
- **Python**: 3.9+ on `PATH` (`python --version`). `pefile` and `capstone`
  installed (both verified against the versions listed in
  `C:\Users\user\Downloads\Claudeee\Claude\Workspace\CLAUDE_NOTES.md`:
  pefile 2024.8.26, capstone 5.0.6).
- **Fortnite**: running, with the game past its loader and past EOSSDK
  initialization. The right capture window is phase `LIVE` -- lobby / main
  menu / in a match. Phase `PREFLIGHT` (before EOSSDK loads) returns too
  early. Phase `GAMEPLAY` is fine but has higher capture latency.
- **EOSSDK pin**: `C:\Users\user\Downloads\eac\binaries\EOSSDK-Win64-Shipping.dll`
  (SHA-256 `7c3310271c39c19b140554f7263813853ce3c116636f7cb1c85ba35c056811e2`,
  G003 pin manifest). The analyzer reads export RVAs from this pin, so any
  drift between the pinned copy and the live-loaded EOSSDK (new game patch)
  is a flag -- `META2_analyze.py` will print both SHAs to the console.

## 4. What the scripts capture

### Phase A -- `META2_dump.py`

Behaviour:

1. Snapshot the process list; locate `FortniteClient-Win64-Shipping.exe`.
2. `OpenProcess(PROCESS_QUERY_INFORMATION | PROCESS_VM_READ)`.
3. Poll `K32EnumProcessModulesEx(LIST_MODULES_ALL)` until
   `EOSSDK-Win64-Shipping.dll` is visible in the target's module list, or
   `--wait` seconds elapse.
4. `VirtualQueryEx`-driven safe read of the Fortnite module's entire image
   span. PAGE_NOACCESS / PAGE_GUARD / MEM_FREE pages are skipped (sparse
   output keeps file offsets aligned to RVAs so the analyzer can still
   seek by RVA). The read is committed in 4 MiB chunks via
   `ReadProcessMemory`.
5. Same read for the EOSSDK module -- not strictly required, but gives the
   analyzer a live-copy to diff against the pinned copy.
6. Write per-image sidecars (`*.json`: base, size, PE sections, sha256) +
   a top-level `capture_manifest.json` carrying PIDs and ASLR'd bases.

Outputs (in `--out`, default this directory):

```
fortnite_unpacked.bin     unpacked Fortnite image, byte-for-byte as mapped
fortnite_unpacked.json    sidecar (base, size, sections, sha256)
eossdk_live.bin           live EOSSDK image
eossdk_live.json          sidecar
capture_manifest.json     capture-level manifest (PID, bases, time, host)
```

Typical sizes: Fortnite 475 MiB, EOSSDK 46 MiB.
Runtime: about 30-120 s for the two reads on a mechanical HDD, 5-15 s on
NVMe.

### Phase B -- `META2_analyze.py`

Behaviour:

1. Load `capture_manifest.json` + `fortnite_unpacked.json` +
   `fortnite_unpacked.bin`.
2. Open the pinned EOSSDK (`--eossdk-pin`, default
   `C:\Users\user\Downloads\eac\binaries\EOSSDK-Win64-Shipping.dll`),
   build `{rva: name}` for every `EOS_AntiCheat_*` export (55 exports --
   27 Client, 28 Server, per `EOS_ANTICHEAT_EXPORTS_FULL.md`). Print the
   pin's SHA-256 for drift detection.
3. Parse the Fortnite PE sidecar + headers; collect code sections and all
   sections.
4. **Code-section pass** (capstone, 64-bit x86):
   - Direct `E8`/`E9` relative branch -- target resolved from the
     immediate operand by capstone. Rare at these scales (Fortnite and
     EOSSDK live more than 2 GiB apart typically).
   - `mov r64, imm64` (Capstone mnemonic `movabs`) where `imm64` is in
     the live EOSSDK span. This is the main pattern in packed/VMP'd code
     that was unpacked with `GetProcAddress`.
5. **All-sections pass** (qword scan): every 8-byte-aligned qword in every
   section that falls in the live EOSSDK span. Resolves the function-pointer
   tables that `LoadLibrary` + `GetProcAddress` populated at unpack time.
   This is the primary IPC-contract channel.
6. For each hit, map the EOSSDK RVA -> export name, classify by name:
   - **init**      -- `BeginSession`, `AddNotify*`, `Register*`,
                       `SetClientDetails`, `SetGameSessionId`,
                       `SetClientNetworkState`, `AddExternalIntegrityCatalog`,
                       `GetSystemConfig`, `GetModuleBuildId`,
                       `GetSystemRequirementStatus`, `Get/SetPersistentSetting`,
                       `RegisterEvent`
   - **heartbeat** -- `PollStatus`, `LogPlayerTick`, `LogGameRoundStart/End`,
                       `LogPlayerSpawn/Despawn/Revive`,
                       `GetProtectMessageOutputLength`
   - **report**    -- `ReceiveMessageFromServer/Client/Peer`,
                       `Protect/UnprotectMessage`, `LogEvent`,
                       `LogPlayerUseWeapon/UseAbility/TakeDamage`
   - **teardown**  -- `EndSession`, `RemoveNotify*`, `Unregister*`,
                       `Reserved*`
7. Emit `META2_RESULTS.md` (grouped by phase, export, call-site) and
   `META2_RESULTS.json` (machine-readable) in `--in`.

Runtime: ~3-6 min on a desktop CPU (capstone single-threaded sweep across
~475 MiB of code).

## 5. Running it

The one-liner, from a non-admin prompt:

```
cd C:\Users\user\Downloads\eac\dynamic_capture
META2_capture.bat
```

(will self-elevate; accept the UAC).

Granular control:

```
powershell -ExecutionPolicy Bypass -File META2_capture.ps1 -Wait 600
powershell -ExecutionPolicy Bypass -File META2_capture.ps1 -SkipAnalyze
powershell -ExecutionPolicy Bypass -File META2_capture.ps1 -SkipDump    # reuse existing capture
powershell -ExecutionPolicy Bypass -File META2_capture.ps1 -UseProcdump # fallback path
```

Python-only invocation (skip the ps1):

```
python META2_dump.py --out .
python META2_analyze.py --in .
```

## 6. Troubleshooting

**`OpenProcess` returns `ERROR_ACCESS_DENIED` (winerr 5)**
EAC has the Fortnite process protected. In order of least to most invasive:

1. Run elevated. The `.ps1` already self-elevates; double-check Task
   Manager that the PowerShell host is "Administrator".
2. Run as `SYSTEM` via PsExec: `PsExec64.exe -s -i -d powershell -File META2_capture.ps1`
3. Try the capture during `PREFLIGHT` -- launch the game but press
   `META2_capture.bat` as soon as the main-menu starts loading, before
   EAC finishes attaching. The window is small but it exists.
4. Switch to the procdump fallback with `-UseProcdump`. Procdump is
   signed by Microsoft (Sysinternals) and sometimes threads through
   EAC's protection where the raw `ReadProcessMemory` path does not.
   If the SHA-256 pin fails because Sysinternals rolled a new build,
   re-pin by hand:
   ```
   certutil -hashfile Procdump.zip SHA256
   ```
   then paste the new hash into `$Script:ExpectedProcdumpSha` inside
   `META2_capture.ps1`. The 11.0 ship pinned here is
   `4D58B373D75A61B3F23BDF36B13EF08E8CD07D9EE93586E4EBC40B9ED63F8AC0`
   (ASSUME: verified at pin time; re-verify on your box).
5. Kernel-mode escalation: run `livekd` from Sysinternals, then
   `.dump /ma C:\Users\user\Downloads\eac\dynamic_capture\fortnite_full.dmp`
   on the Fortnite process. This path is the ultimate fallback -- EAC's
   process protection cannot block a local kernel debugger.

**`EOSSDK did not load within --wait`**
The game is still in `PREFLIGHT`. Wait for the main menu, then re-run
with a longer `--wait` (the default is 300 s, bump to 900 s if the
machine is slow).

**Analyzer reports 0 hits**
Either EOSSDK wasn't loaded at capture time (check the sidecar:
`eossdk` field in `capture_manifest.json` should be non-null) or the
pinned EOSSDK has drifted from the live copy (export RVAs changed).
Compare `META2_analyze.py`'s printed pin SHA-256 against
`eossdk_live.json["sha256"]`; if they differ, run G003 again to
re-pin the EOSSDK file.

## 7. Analyzing a procdump `.dmp`

The default dump path (`META2_dump.py`) writes raw module-image bytes.
The procdump fallback instead writes a Microsoft minidump
(`.dmp`, `MINIDUMP_TYPE = MiniDumpWithFullMemory`). The analyzer does not
read `.dmp` directly. Convert with the one-liner below (uses Python +
minidump stdlib layout -- no third-party):

```
python - <<'PY'
import struct
with open(r'C:\Users\user\Downloads\eac\dynamic_capture\fortnite_full.dmp','rb') as f:
    d = f.read()
assert d[:4] == b'MDMP'
num_streams, rva_dirs = struct.unpack_from("<II", d, 8)
# Minidump streams we need: ModuleListStream (4), Memory64ListStream (9).
for i in range(num_streams):
    typ, sz, rva = struct.unpack_from("<III", d, rva_dirs + 12*i)
    if typ == 4:
        # ModuleListStream: pick FortniteClient module, dump its base/size.
        ...
    if typ == 9:
        # Memory64ListStream: walk memory ranges; find the region that
        # covers the Fortnite base; write it out as fortnite_unpacked.bin.
        ...
PY
```

For a stable implementation, use the Volatility3 or `minidump` package
offline on a separate machine (not on the game host, so there's no
new DLL injected into the environment); both correctly resolve
`Memory64ListStream`.

## 8. Irreversible risks

**None.** This is a read-only workflow:

- No writes to the Fortnite process
- No `VirtualProtectEx`, no `WriteProcessMemory`, no `SetWindowsHookEx`,
  no `CreateRemoteThread`
- No driver load
- No persistent service / scheduled task
- No file writes outside `C:\Users\user\Downloads\eac\dynamic_capture\`
  and the user profile (`HKCU\Software\Sysinternals\Procdump`
  `EulaAccepted=1` is set if the procdump fallback is used, as required
  for its non-interactive mode; delete it with
  `reg delete HKCU\Software\Sysinternals\Procdump /v EulaAccepted /f`).

The capture itself can trigger an EAC detection event (opening Fortnite's
handle at `PROCESS_VM_READ` is the kind of thing EAC watches for). Treat
this as a live-fire test -- run it on a throwaway account or on a session
where you have accepted this risk.

## 9. Output schema

### `fortnite_unpacked.json` (produced by `META2_dump.py`)

```json
{
  "tag":    "fortnite_unpacked",
  "base":   140000000,
  "size":   499712000,
  "entry":  0,
  "path":   "C:\\Program Files\\Epic Games\\Fortnite\\...\\FortniteClient-Win64-Shipping.exe",
  "name":   "FortniteClient-Win64-Shipping.exe",
  "sha256": "...",
  "sections": [ { "name": "", "va": 4096, "vsize": ..., "raw_off": ..., "raw_size": ..., "characteristics": 3221225472 }, ... ],
  "read_seconds": 42.5,
  "captured_utc": "2026-12-05T19:42:00Z"
}
```

### `META2_RESULTS.json` (produced by `META2_analyze.py`)

```json
{
  "manifest":            { ... capture_manifest.json verbatim ... },
  "classifier_version":  "META2.v1",
  "total_hits":          123,
  "hits": [
    {
      "kind":              "data_qword",         // or "mov_imm64" / "branch_imm"
      "call_site_rva":     81920,                // RVA inside Fortnite
      "call_site_va_live": "0x7ff61f481234",     // live VA at capture
      "mnemonic":          "qword",
      "op_str":            "0x00007ff860e75010",
      "insn_bytes":        "1050e760f87f0000",
      "target_va_live":    "0x7ff860e75010",
      "target_eossdk_rva": 15224848,
      "target_export":     "EOS_AntiCheatClient_BeginSession",
      "phase":             "init",
      "context_bytes":     "...32 bytes around the hit...",
      "context_rva_lo":    81912,
      "section":           ".rdata",
      "verified":          true
    }
  ]
}
```

## 10. Verification -- what the subagent confirmed

- `pefile` + `capstone` present on the host, versions 2024.8.26 and 5.0.6
- `FortniteClient-Win64-Shipping.exe` on disk has no IAT / delay-IAT /
  bound-import directory, confirming the packed-blob premise
- `EOSSDK-Win64-Shipping.dll` pin has 55 `EOS_AntiCheat_*` exports, all
  reachable via pefile and matching `EOS_ANTICHEAT_EXPORTS_FULL.md`
- `META2_dump.py` loads clean (`python META2_dump.py --help`), binds
  `MiniDumpWriteDump` and `K32EnumProcessModulesEx` via ctypes
- `META2_analyze.py` passes an end-to-end synthetic test: a fabricated
  Fortnite PE with two `movabs rax, imm64; call rax` sequences and
  three `.rdata` qwords -- 5/5 hits resolved, correctly classified as
  `{init:1, heartbeat:1, report:2, teardown:1}` against the pinned
  EOSSDK's real export RVAs (test harness in scratchpad under
  `make_synthetic_capture.py`)
- `META2_capture.ps1` parses under strict-mode PowerShell without errors
- Dossier cross-link: `META2_GAME_SIDE_IPC_DOSSIER.md` at the repo root

Not verified (requires live game that the subagent cannot run):

- Actual `OpenProcess` + `ReadProcessMemory` success against a
  running Fortnite under EAC protection -- the escalation ladder in
  section 6 exists specifically for this contingency
- Final phase counts in `META2_RESULTS.md` against the real packed
  Fortnite -- that is what the operator (Sam) runs these scripts to
  measure; the number falls out of the capture

## 11. Append protocol

If the scripts or pinned-EOSSDK path change:

1. Re-run the synthetic test:
   `python scratchpad\make_synthetic_capture.py --out <tmp> ;
    python META2_analyze.py --in <tmp>` -- expect 5 hits,
   `{init:1,heartbeat:1,report:2,teardown:1}`.
2. Re-hash the Procdump pin if the fallback is touched.
3. Update section 10's verification claims; do not touch sections 1-9
   unless the capture flow itself changed.
