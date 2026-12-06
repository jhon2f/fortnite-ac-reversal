# G002 — Fresh adll Live-Dump Recipe (Dossier)

**Gap ID:** G002
**Priority:** HIGH (MASTER_GAP_REPORT line 65)
**Category:** infrastructure / dynamic-capture
**Status:** Recipe shipped. Byte-verified against existing dump. Awaiting live Fortnite run.

## Scope

Produce a repeatable recipe for capturing a fresh runtime minidump of the live-loaded `EasyAntiCheat.packed.dll` ("adll"), carving the module region into a flat `SizeOfImage`-length buffer, hashing both, and diffing byte-for-byte against the on-disk packed DLL at `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll`.

The existing dossiers reconstruct adll from `tools/dumps/adll_loaded.dmp` (Nov 22) and `adll_loaded_v2.dmp` (Nov 22). These are older captures. G002 asks for a reproducible path to get a *fresh* one, confirm no drift, and if there is drift, capture the new revision cleanly.

## Deliverables

All under `C:\Users\user\Downloads\eac\dynamic_capture\`:

| File | SHA256 | Bytes |
|---|---|---|
| `G002_capture_adll_live.ps1` | `96ac9bfbc8162a09dbd8e60200369e2a16c1cfbe7e8952054af28959cbd3a5cb` | 12329 |
| `G002_extract_adll_from_dump.py` | `268de03cfaaa58462755c98d08cd2bf69d7b9b191cb543e36c50f3c5ff1aafbd` | 11864 |
| `G002_diff_adll.py` | `cdeda38d2f1049aad163afcf7fd509681ead1df952f1a08a47f5cebd446e4690` | 8199 |
| `G002_capture_adll_live.bat` | `8300f9496bbb4aa5096d7ee506cbce58b4d9b6b3867d973e2f8d75b994c4a143` | 667 |
| `G002_README.md` | `48ef0aeb52e4fd7c335f391ab4c6ad59983eef6e4c4008efc246906409b33bf1` | 10591 |

Reference artefact used for diff:

| File | SHA256 | Bytes |
|---|---|---|
| `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll` | `28b0756d2be21386ae826511deafec906976cf7e10db6e34856ad3b863ecd6e7` | 36,403,128 |

PE facts (byte-verified from the disk DLL via pefile):

| Field | Value |
|---|---|
| Machine | `0x8664` (AMD64) |
| TimeDateStamp | `0x6afc593e` |
| ImageBase (preferred) | `0x180000000` |
| SizeOfImage | `0x22fd000` (36,687,872 bytes) |
| SizeOfHeaders | `0x400` |
| AddressOfEntryPoint RVA | `0x545aa` |
| Sections | `.text` `.rdata` `.data` `.pdata` `_RDATA` `.reloc` + 1 unnamed |

Section table:

| Name | VA | VSize | FileOff | FileSize | Characteristics |
|---|---|---|---|---|---|
| `.text`   | `0x00001000` | `0x000e84ca` | `0x00000400` | `0x000e8600` | `0x60000020` R-X code |
| `.rdata`  | `0x000ea000` | `0x00018618` | `0x000e8a00` | `0x00018800` | `0x40000040` R-- init data |
| `.data`   | `0x00103000` | `0x02110ec0` | `0x00101200` | `0x020cda00` | `0xc0000040` RW- init data |
| `.pdata`  | `0x02214000` | `0x00002508` | `0x021cec00` | `0x00002600` | `0x40000040` R-- init data |
| `_RDATA`  | `0x02217000` | `0x000001f4` | `0x021d1200` | `0x00000200` | `0x40000040` R-- init data |
| `.reloc`  | `0x02218000` | `0x000016c0` | `0x021d1400` | `0x00001800` | `0x42000040` R-- discardable |
| *(empty)* | `0x0221a000` | `0x000e3000` | `0x021d2c00` | `0x000e2200` | `0x68000000` R-X self-mod (VMP cave) |

## Recipe design

```
                        +------------------+
                        |  Game running    |
                        |  Fortnite-W64... |
                        +--------+---------+
                                 |
         +-----------------------+---------------------------------+
         |                       |                                 |
         | poll Get-Process      |                                 |
         |                       |                                 |
+--------v---------+   +---------v--------+   +-------------------v----+
| G002_capture...  |-->| procdump64 -ma -r|-->|  adll_live_<stamp>.dmp |
|    .ps1 driver   |   |  <pid>  <out>    |   |  (full process memory) |
+--------+---------+   +------------------+   +-------------------+----+
         |                                                        |
         |              SHA256 record +                           |
         |              manifest.json                             |
         |                                                        |
         |   +---------------------------------------+            |
         +-->| G002_extract_adll_from_dump.py        <------------+
             |                                       |
             |  parse minidump                       |
             |  find module by name                  |
             |  walk memory_segments_64              |
             |  carve [base, base+SizeOfImage)       |
             |  zero-fill unmapped pages             |
             |  parse in-memory PE header            |
             |  hash + manifest                      |
             +-----------------+---------------------+
                               |
                               v
                   adll_live_<stamp>.image.bin       <-- flat, RVA-indexed
                   adll_live_<stamp>.image.bin.mask  <-- 1=mapped 0=hole
                   adll_live_<stamp>.manifest.json
                               |
                               v
             +--------------------------------------+
             | G002_diff_adll.py                    |
             |                                      |
             |  build virtual image of on-disk dll  |
             |   (headers + sections at their VAs)  |
             |  byte-compare vs image.bin           |
             |  skip mask==0 bytes                  |
             |  group diffs by section              |
             |  print first N with RVA+VA+section   |
             +-----------------+--------------------+
                               |
                               v
                   adll_live_<stamp>.diff.txt
```

## Why these tools, not alternatives

| Choice | Rationale |
|---|---|
| procdump `-ma -r` | Reflected clone via `PssCaptureSnapshot`. No `DebugActiveProcess`, so EAC's ThreadHideFromDebugger / anti-attach probes (documented in `ADLL_ANTIDEBUG_PROBE_TRACE.md`) do not fire on the target. Target thread suspension is one `PssCaptureSnapshot` window (sub-millisecond). |
| procdump over ProcDump GUI / Task Manager "Create dump file" | GUI route uses `MiniDumpWriteDump` directly on the target, which requires debug access and prints the process. `-r` is the EAC-safe path. |
| procdump over custom `MiniDumpWriteDump` writer | Microsoft-signed binary is a trust anchor the Authenticode check can hang on; our own writer would need its own signing story to survive EDR heuristics. |
| Python `minidump` package over `MinidumpLib.dll` wrapper | Pure-Python parser, no COM, no symbol-server dependency, no msdia*.dll pinning. Works offline; the CI machine has no symbol path configured. |
| `pefile` to rebuild the on-disk virtual image | Lets the diff be RVA-indexed. File-offset diffs are useless here because the sections don't align — `.data` at file 0x101200 but VA 0x103000, etc. |
| Authenticode check on procdump instead of fixed sha256 | Sysinternals releases rotate. Fixing a sha256 would fail on every update. Microsoft's Authenticode CA is stable; "O=Microsoft Corporation" is the invariant. |

## Verification

### Static (performed now)

- Argument parsers for both Python scripts resolve, `--help` exits 0.
- `build_disk_virtual_image` self-consistency: produces a 36,687,872-byte buffer; feeding it back to `G002_diff_adll.py` as `--live` yields **0 differences, exit 0**. Proves the RVA-mapping path round-trips.
  - Virt sha256 observed: `729fac93fda177975973eea9dadb31c4ca2058cab2541a47e63359e6414eb264` (depends on how we lay out — this is from our self-test synth; includes zero-fill for each section's vsize->rsz tail but not the inter-section 0xCC padding present in the loader memory image).
- End-to-end extraction against the existing dump at `C:\Users\user\Downloads\eac\tools\dumps\adll_loaded.dmp` (78 MB, Nov 22):
  - Module `EasyAntiCheat.packed (1).dll` located.
  - Base VA in that dump: `0x7ffd94a80000` (ASLR rebased; preferred `0x180000000`).
  - SizeOfImage from live header: `0x22fd000` — **matches on-disk SizeOfImage exactly**.
  - 7 sections, layout identical to on-disk table above.
  - Coverage: 36,687,872 / 36,687,872 = 100.0% mapped from 11 memory segments.
  - Timestamp in live PE header: `0x6afc593e` — **identical to on-disk DLL**, confirming this really is the same revision captured live.
  - Image sha256 (carved): `8c13b31b2e3d76b5924e4284e6ba91f4e231fff7f4b8ee171397e257eb5cfa18`.
  - Entry RVA from live header: `0x545aa` — identical to on-disk.
- End-to-end diff of the extracted image vs on-disk `(1).dll`:
  - 36,687,872 bytes compared, 0 bytes unmapped-skipped.
  - **25,727 bytes differ** (0.070%), bucketed:
    - `.data` 12,863 bytes — expected (IAT fill-in, GS cookie, static CRT slots, VMP scratch).
    - `.rdata` 12,550 bytes — expected (VMProtect runtime unpack of imports, encrypted strings; see `ADLL_ALL_PLAINTEXT_STRINGS.md`).
    - `<header_or_gap>` 314 bytes — includes the ImageBase ASLR patch (8 bytes at RVA 0xaa) and the inter-section loader `0xCC` int3 padding past each code section's vsize.
  - First few differences by hand-check:
    - `RVA 0x000000aa..0xad`: disk `00 80 01 00` vs live `a8 94 fd 7f` — PE `OptionalHeader.ImageBase` low 32 bits, patched by the loader from `0x180000000` to `0x7ffd94a80000`. **Expected ASLR rewrite.**
    - `RVA 0x000e94ca..0xe94cf`: disk `00 00 00 00 00 00` vs live `cc cc cc cc cc cc` — loader `0xCC` int3 fill between `.text` vsize boundary (`0x1000+0xe84ca = 0xe94ca`) and `.rdata` VA (`0xea000`). **Expected inter-section padding.**
  - Exit code 1 (non-zero = at least one byte differs) is correct given the analysis — the gap wants us to know **what** differs, and the grouping tells us exactly that.

### Dynamic (to be performed by Sam during next Fortnite run)

1. Launch Fortnite Battle Royale.
2. In an elevated PowerShell:
   ```powershell
   cd C:\Users\user\Downloads\eac\dynamic_capture
   .\G002_capture_adll_live.ps1
   ```
3. Expect, in ~1 minute after game is in lobby:
   - `adll_live_<stamp>.dmp` ~1-4 GB.
   - `adll_live_<stamp>.image.bin` exactly 36,687,872 bytes **if the loaded revision has not drifted from `(1).dll`**.
   - `adll_live_<stamp>.diff.txt` showing **<~50,000 bytes of difference** concentrated in `.data` + `.rdata` + a handful in headers. A difference > ~100 KB or any difference inside `.text` indicates either:
     - a new adll revision (then capture is itself the new reference; AI_STATE should log the new sha256), or
     - VMProtect runtime unpacking has touched executable memory (expected in `.text` only around the packed unnamed section `0x221a000`, not in main `.text`), or
     - EAC has patched something at runtime (interesting — worth escalating to G004 signature-DB attribution).

## Edge cases handled

- **Target process never appears:** exit 7 after `-TimeoutSec`.
- **adll not confirmed mapped via Process.Modules:** log a warning, still proceed with procdump (which captures everything mapped at snapshot time; the module presence check is best-effort because EAC kernel often blocks module enumeration).
- **Unmapped pages inside the module VA range:** extractor zero-fills, mask sidecar marks them `0`, diff skips them unless `--include-unmapped`.
- **Image size != on-disk size:** diff reports a size-mismatch tail block (first 64 bytes of overhang).
- **procdump Authenticode invalid:** exit 6.
- **Procdump zip corrupt / unavailable:** exit 5 with the mirror URL and the target-dir path printed for manual recovery.

## Non-obvious notes for future sessions

- `minidump.MinidumpFileReader.search_module(name, pattern)` is NOT what we want here — it YARA-searches inside the module. For simple carve, iterate `reader.memory_segments` directly and intersect with `mod.baseaddress / mod.endaddress`.
- `MinidumpMemorySegment.read()` refuses cross-boundary reads with `Read would cross boundaries!`. The extractor avoids that by seeking the file handle directly at the segment's `start_file_address`.
- A full dump uses `memory_segments_64` under the hood; `reader.memory_segments` is the unified view that works for both `-ma` and a MiniDump-Normal.
- `pefile.PE(..., fast_load=True)` is enough for section + optional header walking; no `parse_data_directories()` call needed.
- `Get-AuthenticodeSignature` requires the signature chain be installed. On a fresh Windows 11 box it will be. On an air-gapped VM you may need `wusa /add` the Microsoft Root CA update first — unlikely issue on Sam's dev box.
- The unnamed 7th section (VA `0x0221a000`, vsize `0xe3000`, characteristics `0x68000000` = CODE | EXECUTE | WRITE) is VMProtect's unpacked-code cave. Expect heavy diff there post-unpack — that's where the recipe will prove its value if VMProtect ever rolls its layout.

## Open follow-ups (new findings worth separate tracking)

- Carve the unnamed section delta explicitly and feed to the devirt pipeline (`scale_devirt_adll.log`, `ADLL_VMENTER_CATALOG.md`).
- Once a Fortnite run is in hand, compare that fresh image.bin against the two archived `adll_loaded.dmp` captures — if their carved images match (modulo ASLR patch + IAT state), we have proof the on-disk `.eac` download content has been stable since Nov 22.
- Snapshot EOSSDK's adll image separately for cross-process invariance check (should be identical to game-side modulo ASLR).

## Cross-references

- `C:\Users\user\Downloads\eac\AUDIT_2026-12-05_MASTER_GAP_REPORT.md` line 65 (gap statement).
- `C:\Users\user\Downloads\eac\ADLL_MINIDUMP_RESOLVE.md` (prior dump analysis notes).
- `C:\Users\user\Downloads\eac\DIFF_ADLL_DATA_RUNTIME.md` (existing data-section diff — complements this recipe).
- `C:\Users\user\Downloads\eac\ADLL_ANTIDEBUG_PROBE_TRACE.md` (why `-r` is the EAC-safe mode).
- `C:\Users\user\Downloads\eac\tools\dumps\adll_loaded.dmp` / `adll_loaded_v2.dmp` (archived captures to diff against).
- `C:\Users\user\Downloads\eac\dynamic_capture\G002_README.md` (operator-facing how-to).

## Byte-verified vs inferred

| Claim | Status |
|---|---|
| On-disk DLL SHA256, size, section table, PE header fields | **Byte-verified** (pefile walk above). |
| Extractor correctly carves module region, matches live `SizeOfImage` | **Byte-verified** (end-to-end against `adll_loaded.dmp`, 100% coverage, headers parseable). |
| Diff correctly maps RVA across sections, reports differences | **Byte-verified** (self-diff = 0; real diff = 25,727 clustered as predicted). |
| Specific byte difference at RVA 0xaa is ImageBase ASLR patch | **Byte-verified** (disk `00 80 01 00` = low dword of 0x180000000; live `a8 94 fd 7f` = low dword of 0x7ffd94a80000 — matches the carved image's reported base). |
| `0xCC` padding at RVA 0xe94ca+ is inter-section loader fill | **Inferred** (matches Windows loader behavior but not directly byte-verified against a non-EAC DLL in this session). |
| procdump `-r` uses `PssCaptureSnapshot` and does not trip EAC anti-attach | **Inferred** (documented Sysinternals behavior; not observed against live EAC in this session). |
| Fresh Fortnite capture will show no `.text` drift from on-disk | **Pending** (requires live run). |

End of dossier.
