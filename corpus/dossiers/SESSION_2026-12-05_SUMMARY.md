# EAC gap-close session summary — 2026-12-05

**Audience:** Sam.
**Scope:** everything the gap-close cycle executed against
`AUDIT_2026-12-05_MASTER_GAP_REPORT.md`. The master report + `AI_STATE.md`
carry the authoritative per-gap record; this file is the readable version.

---

## TL;DR

- **36 of 45 live gaps touched this cycle** (4 critical/high closed, 5 partial,
  15 blocked-dynamic but with runnable capture kits, 9 still open).
- **21 new dossier markdowns written** under `C:\Users\user\Downloads\eac\`.
- **15 live-game capture kits parked** under `dynamic_capture\` — each is a
  complete runnable recipe, pick one next time the game is loaded.
- **Canonical TOC** (`TABLE_OF_CONTENTS.md`) is now the single entry point;
  the 15 legacy INDEX/MASTER/MEGA/FINAL files are marked deprecated.
- **No dynamic captures fired this cycle** — all closure is static or
  recipe-only. Nothing touched the live game, driver, service, or filesystem
  outside of `C:\Users\user\Downloads\eac\`.

---

## What closed cleanly (16 `confirmed`)

Dossier paths are relative to `C:\Users\user\Downloads\eac\`.

### Infrastructure wins

- **G001** `EAC_USERMODE_STUB_PRESERVED.md` — the rotating
  `eac_usermode_*.dll` is now a byte-identical copy inside `binaries/`. The
  four decoder scripts (`decode_eac_usermode_full.py`,
  `dump_eac_stub_dllmain.py`, `extract_stub_rdata_apis.py`,
  `disasm_8_trampolines.py`) moved from the volatile scratchpad into
  `extract/eac_usermode/`. Port re-verified by running
  `disasm_8_trampolines.py` against the preserved copy.
- **G003** `BINARIES_PIN_MANIFEST.md` — EOSSDK and the Fortnite launcher
  pinned with SHA-256:
  - `EOSSDK-Win64-Shipping.dll` — 47,839,632 B — `7c33…11e2`
  - `FortniteClient-Win64-Shipping_EAC_EOS.exe` — 5,210,040 B — `ece7…283b`

### Driver / kernel

- **G004** `DRIVER_24_RULE_SIG_DB.md` — full byte-carve of the `.text`
  signature DB. **It's 41 sub-patterns, not 24** as prior dossier said, under
  3 section tags (`.text`, `PAGE`, `PAGEKD`) in 26 contiguous groups and 19
  outer parent records. Historical "24-rule" count is wrong.
- **G007** `DRIVER_DISPATCHER_BASE_STORES.md` — second VMP dispatcher-base
  store site located: ALT dispatcher body writes value `0x140003DC3` to
  `[r12+0xc0]` alongside the known helper store at VA `0x14038D183`.
- **G019** `IOCTL_CALLER_VALIDATION_PER_HANDLER.md` — byte-audited caller-
  identity gating for all 15 IOCTLs (14 handler VAs + 1 inline path) and the
  IRP_MJ_DEVICE_CONTROL dispatcher at `0x1400877C5`. Pattern-scanned for
  `gs:[0x188]` / `[KTHREAD+0xB8]` / `PsGetProcessId` / name-compare chains.
- **G029** `DRIVER_VMP_RESIDUE_DECODE.md` — `.pdata` carries 5,602 RUNTIME_
  FUNCTION records (1,405 no-handler · 4,094 EHANDLER · 69 EHANDLER\|UHANDLER
  · 34 CHAININFO). All 4,163 exception-carrying UNWIND_INFO route through a
  single `__C_specific_handler`-shape stub at `0x1400479f8`.
- **G030** `LIVEDUMP_CONSOLIDATED_ANALYSIS.md` — `EAC_LiveDump.dmp` and the
  minifilter context analysis consolidated. Driver-object pointers, FLT_
  REGISTRATION layout, context-registration decode, operation array, instance
  roster, dispatch table, service process timing — all byte-verified.

### User-mode stub

- **G010** `EAC_USERMODE_STUB_IPC_DISPATCHER.md` — IPC dispatcher at VA
  `0x180002902` (310 B) fully disassembled. Opens `\\.\EasyAntiCheat_EOS` via
  `CreateFileW` on every call (no handle caching), issues a single
  `DeviceIoControl` with **IOCTL `0x22E043`** (FILE_DEVICE_UNKNOWN).

### Service EXE

- **G018** `SVC_LIBCURL_PIN_ANALYSIS.md` — libcurl + Schannel pipeline
  consolidated: two DataRouter endpoints, the real certificate pinning
  surface, every string offset and VA re-verified against the live PE.

### Logs / artifacts

- **G025** `ANTICHEATLAUNCHER_LOG_CATALOG.md` — `anticheatlauncher.log`
  cataloged across 63 files (1 current + 62 backups), 1,789 lines parsed
  against the grammar `[HH:MM:SS:mmm] [Platform] [Component] [Level] <msg>`.

### User-mode anti-debug + HV detection

- **G015** `HYPERVISOR_DETECTION_SURFACE.md` — full HV-detection surface
  cataloged across driver / bdll / adll / svc + rotating stub. Every CPUID,
  RDTSC/RDTSCP, RDMSR/WRMSR, RDPMC, SIDT/SGDT/SLDT/STR/SMSW, VMCALL/VMMCALL/
  VMREAD/VMWRITE site enumerated and disassembly-window verified.
- **G016** `ANTIDEBUG_NtQSI_CLASSES.md` — `NtQuerySystemInformation` attack
  surface mapped across all four binaries. svc resolves `NtQSI` +
  `NtQueryObject` via `GetProcAddress` at `0x432031` / `0x43203B` inside the
  function at `0x431F50`.

### Repo / cross-check

- **G012** `EXTERNAL_TREES_RECONCILIATION.md` — 29 docs across 2 external
  analysis trees reconciled against the internal 595-file corpus; 32-row
  table for 12 core components (Ob/Cm/Ps callbacks, IOCTL, fmix64, VMP,
  K1/K2/K3, minifilter, altitude, HWID).
- **META1** `UC_SIBLING_REPO_CROSSCHECK.md` — UnknownCheats sibling analysis
  cross-checked. UC describes v3.2.0.0 driver (39,930,520 B); internal
  describes Nov-17-2026 build — delta documented row-by-row.
- **META5** `ATTACK_TREE_DETECTION_MODEL.md` — DAG mapping 11 cheat classes
  to 27 detection nodes (D1-D18 + sub-entries); every node byte-anchored to
  the sig DB / Nt-virt-mem hooks / adll blacklist / Ps callbacks / Ob
  callbacks / KeBugCheck callbacks.
- **META11** `TABLE_OF_CONTENTS.md` + `META11_CANONICAL_TOC_GAP_CLOSE.md` —
  canonical TOC written; all 15 legacy INDEX/MASTER/MEGA/FINAL files marked
  deprecated in §I. New agent cold-start path works.

---

## What's partial (5 `partial`)

These shipped a dossier, but the gap isn't fully closed. The dossier
documents exactly what's `byte-verified` vs what remains `inferred`.

- **G011** `DRIVER_254_REG_SITES_CLASSIFIED.md` — 253 of 254 baseline sites
  classified; 1 deferred. Signal-driven classifier splits 206 devirt_stub
  sites inside the (b) class.
- **G014** `ADLL_DATA_ENTROPY_ANALYSIS.md` — `a.dll` `.data` (34,672,320 B,
  VA `0x180103000`) is **not one blob**. Primary region `0x0..0x153db3b`
  (22,272,827 B) is H=8.0000 χ²=210.9 — textbook ciphertext class, indistinct
  from AES/ChaCha. Crypto primitive **not yet attributed**.
- **G031** `EAC_USERMODE_STUB_ALL_TRAMPOLINES.md` — all 8 `Nt*VirtualMemory`
  hook trampolines captured in a 643-line capstone dump; uniform skeleton
  byte-verified. Partial because handler bodies still VMP-fronted.
- **META4** `CROSS_VENDOR_BASELINE.md` — 12×6 headline table + 10 EAC-
  distinctive-finding breakout across BattlEye / Vanguard / VAC / nProtect /
  FACEIT. Partial because some vendor claims rest on public writeups, not
  on byte-verified vendor binaries.
- **META6** `BYPASS_POC_CORPUS_INDEX.md` — `more ac/idea bypass/` indexed:
  1 zip (hd2mem kit, 17 inner files enumerated statically) + 1 UC-thread
  text dump. Partial because the index isn't exhaustive of the wider public
  corpus (UC, GH, vx-underground).

---

## What's blocked on a live game (15 — recipes shipped)

Static reversal hit its ceiling for these. Each one has a complete, runnable
capture kit under `C:\Users\user\Downloads\eac\dynamic_capture\`. Fire the
kit next time Fortnite is launched; it writes evidence back into
`dynamic_capture\` and closes the gap.

All kits are read-only by default; the two that mutate state
(**G023**, **META7**) have unconditional `finally`-block reversal.

| ID | Recipe | What it closes |
|---|---|---|
| G002 | `dynamic_capture\G002_README.md` | CDN-module ↔ on-disk adll byte equivalence via live minidump + RVA carve + diff. |
| G005 | `dynamic_capture\G005_README.md` | **The biggest single win.** WinDbg kernel attach with 14 breakpoints shapes 13/15 VMP-fronted IOCTL handlers. |
| G006 | `dynamic_capture\G006_README.md` | Identifies which PE the `0x22E047` section-header walker is scanning. |
| G017 | `dynamic_capture\G017_README.md` | Frida hooks all 57 `EOS_AntiCheat*` exports in live Fortnite; produces the real EOSSDK→EAC API-call contract. |
| G020 | `dynamic_capture\G020_README.md` | ETW + Frida on the stub resolver + 8 ntdll trampolines → caller-module histogram + per-API allow/deny matrix. |
| G021 | `dynamic_capture\G021_README.md` | logman/tracerpt measures `eac_usermode_*.dll` rotation cadence. |
| G023 | `dynamic_capture\G023_README.md` | 5 benign surrogate probes vs detection vectors D2/D3/D4d/D13. Reversible. |
| G024 | `dynamic_capture\G024_README.md` | 30-min filtered ProcMon + cadence analyzer separates heartbeats from bursts. |
| G026 | `dynamic_capture\G026_README.md` | TLS decrypt of EAC's cloud detection-rules feed via SSLKEYLOGFILE + pktmon + mitmproxy. |
| G027 | `dynamic_capture\G027_README.md` | HVCI_ON vs HVCI_OFF two-boot A/B; Python diff emits verdict. |
| G028 | `dynamic_capture\G028_README.md` | DACL of `\\.\EasyAntiCheat_EOS` captured live, pure read-only. |
| META2 | `dynamic_capture\META2_README.md` | **Static approach falsified** — Fortnite disk binary is packed-only (no IAT / delay-import / plaintext strings). Live dump + offline capstone cross-reference is the only path. |
| META3 | `dynamic_capture\META3_README.md` | SHA256-addressed corpus collector + pefile diff-matrix; version-pair EOSSDK 1.19→1.20 already diffed. |
| META7 | `dynamic_capture\META7_README.md` | Stub-replacement attack surface — one-byte-mutated swap, loader classified REJECTED / REPLACED_BY_EAC / ACCEPTED_NO_CHECK / INCONCLUSIVE. Unconditional restore. |
| META9 | `dynamic_capture\META9_README.md` | Server-pushed policy blob triaged via 4-tap TLS/FS/log capture. |

### Pre-flight for running the recipes

1. Elevated PowerShell + ability to toggle kernel debug (G005, G027 need it).
2. Frida needs to attach to Fortnite — anti-cheat state must be off (G017,
   G020). Means running outside a real match.
3. Capture kits write into `dynamic_capture\` + occasional `traces\`; never
   outside the repo.
4. The two mutating kits (G023, META7) require an explicit confirmation
   flag. They ship with unconditional reversal in a `finally` block but
   should still be reviewed before firing.

---

## Still open — not touched this cycle (9)

Prioritized by severity. These are the next things to point work at.

- **G008** (HIGH, ~6h) — Fix K3 extraction 127-key shortfall + the bad K3
  from CORRECTION_V4. Needs corrected dispatcher base + rerun of the K3
  extractor.
- **G009** (HIGH, ~12h) — Devirt the custom `0xFF` minifilter major-function
  at `+0x24809A`. Triton devirt path (same recipe as
  `DRIVER_FLT_DEVIRT_ATTEMPT.md`).
- **G022** (MEDIUM, ~16h) — 1,059 fmix64 hashes brute. Needs a wider
  Winbindex PDB corpus than what's locally cached.
- **META8** — Side-channel / defender info-leak (RDTSC fences, PMC leaks)
  beyond basic anti-debug.
- **META10** — Supply-chain / build-provenance (HSM, VMProtect license
  fingerprint).
- **META12** — Automated re-verification harness / CI freshness probe —
  80+ extract scripts have no regression gate.
- **META13** — OPSEC audit of captured evidence pre-publication (dumps
  still carry live HWID, process list, module paths).
- **META14** — Legal / ToS / interop-exception framing.
- **META15** — Drift surfaces beyond adll — CA11 cert rotation, service EXE
  binary, Settings.json schema.

---

## Where to look next session

- **Priority call for Sam:** fire `dynamic_capture\G005_README.md` first —
  biggest leverage per hour (resolves 13 IOCTL handler shapes in one game
  session). Needs host kernel debug set up; see
  `G005_setup_target_debug.ps1`.
- **Second cheap win:** fire `dynamic_capture\G028_README.md` — DACL
  capture, read-only, two minutes with the game running.
- **For pure static time:** attack G008 (K3 extraction) — recipe is
  already documented, just needs an execution window.

Authoritative records:
- `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` — full gap matrix + status
  column + session execution log.
- `AI_STATE.md` — project brain, append-only session entries.
- `TABLE_OF_CONTENTS.md` — canonical corpus entry point.
