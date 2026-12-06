# AI_STATE.md — EAC Reverse Engineering Project Brain

Last updated: 2026-12-05
Branch/commit: not a git repo yet — raw file tree under `C:\Users\user\Downloads\eac\`

## Project snapshot
- **What this repo does**: Full byte-level reverse engineering of Easy Anti-Cheat for Epic Online Services (EAC). Goal: document every identifier the game uses + every check and how it works, with byte-level proof against raw PE bytes.
- **Main language/framework**: Python 3.11 scripts for byte-level analysis; Capstone + pefile + pdbparse for PE decoding; Triton + miasm + z3-solver for VMP devirtualization.
- **Entry points**:
  - `MASTER_VERIFICATION_STATUS.md` — the canonical dossier (§5a through §5ct, 152 byte-verified artifacts)
  - `extract/*.py` — 80+ byte-extraction scripts
  - `BYTE_VERIFIED_CLAIMS.md` — repo-safe consolidated claims
  - `docs/EAC_COMPLETE_DOSSIER.md` — consolidated runtime + static reference
  - `docs/HANDOFF_FOR_CLAUDE.md` — agent handoff document
- **How to run locally**: `python extract/<script>.py` — each script byte-extracts one artifact from the EAC PEs and writes its `.md` output to the project root.

## Architecture map
- `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys` — driver (46.5 MB, VMP, LLD-linked, "Core.pdb")
- `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll` — bdll (24.7 MB, VMP, UNSIGNED, internal name "b.dll", manual-map-only)
- `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll` — adll (36.4 MB, VMP, internal name "a.dll", 627 chains fully devirted)
- `C:\Program Files\Epic Games\Fortnite\...\EOSSDK-Win64-Shipping.dll` — eossdk (47.8 MB, MSVC, PGO)
- `C:\Program Files\Epic Games\...\FortniteClient-Win64-Shipping_EAC_EOS.exe` — launcher (5.2 MB, LLD, internal name "start_protected_game.pdb")
- `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe` — svc (1 MB, 32-bit LLD, internal name "EasyAntiCheat_EOS_Setup.pdb")
- `extract/` — byte-extraction scripts (80+ scripts shipped)
- `MASTER_VERIFICATION_STATUS.md` — master dossier, §5a..§5ct
- `BYTE_VERIFIED_CLAIMS.md` — consolidated claims safe for publication
- `tools/ghidra_12.2_PUBLIC/` — Ghidra install for Diaphora + manual analysis

## Pinned binaries (SHA256)
- `binaries/eac_usermode/eac_usermode_485212454814.dll` = `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`
- `binaries/eossdk/EOSSDK-Win64-Shipping.dll` = `35D960292E1C4D379D744913EF19169ACA3BF479683FB104CFCD270079635B60`
- `binaries/launcher/FortniteClient-Win64-Shipping_EAC_EOS.exe` = `623C2D5AB02D9B2ADDEA963AE9028BAA39AEAA424248287F700B9BCED48B2E02`
- `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys` = `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`

## Invariants / Never do
- **NEVER** ship a claim that isn't byte-verified against raw PE bytes or disassembled output.
- **NEVER** publish anything not in `BYTE_VERIFIED_CLAIMS.md` as a "safe" finding — Sam's directive: no wrong finishings in the final repo.
- **NEVER** paraphrase or guess an offset — every integer in the dossier must be byte-grepped or structurally parsed.
- **NEVER** mark a semantic claim as "verified" without manual disassembly or symbolic-execution trace.
- **NEVER** skip verification because "pattern matches" — cross-check against known false-positive baselines (see §5cr).
- If the literal "every single line manually verified" condition is unsatisfiable, say so and ship the best-available byte-verified subset.
- Preserve the distinction between "byte-level proven" (static PE inspection) and "semantically proven" (devirted + manually read).

## Current objective
- **Goal**: Document EAC's anti-cheat, ban, tracing, and detection systems at byte-verified semantic depth, including live runtime behavior.
- **Current coverage**:
  - EAC architecture, launch flow, kernel driver, minifilter, 15 IOCTL codes, notify callbacks, user-mode stub, network endpoints, decrypted telemetry, HWID fingerprinting, ban taxonomy — documented in `docs/EAC_COMPLETE_DOSSIER.md`.
  - Full VMP C-level devirtualization is **not** complete. `0x22E047` is native; the other 12 unresolved IOCTL handlers remain VMP-fronted.
- **Acceptance criteria**:
  1. Every documented claim traceable to raw PE bytes, live debugger output, or decrypted runtime capture.
  2. Detection/ban behavior documented with explicit evidence tiers and known blind spots.
  3. Full devirtualization of the remaining VMP handlers, or an explicit dynamic-capture substitute with recorded evidence.
- **Not a goal**: guaranteeing undetected cheating; server-side policy cannot be fully observed from the client.

## Task queue
### Now
- [x] Preserve rotating eac_usermode stub + analysis scripts — `EAC_USERMODE_STUB_PRESERVED.md`.
- [x] Pin EOSSDK + launcher + service + settings/certs with SHA256 — `BINARIES_PIN_MANIFEST.md`, `binaries/DRIFT_MANIFEST.json`.
- [x] Submit 1,059 fmix64 hashes to OALabs HashDB — **0 hits**, `extract/hashdb_hunt_results.json`.
- [x] Run local kernel-export brute-force — **0 matches**, `FMIX64_BRUTEFORCE.md`.
- [x] Devirt custom `0xFF` minifilter — decoy/no-op, `DRIVER_FLT_0xFF_MAJOR_DEVIRT.md`.
- [x] Fix K3 extraction shortfall — `K3_EXTRACTION_FIXED.md`.
- [ ] Extract live-decrypted driver image with `runbook/22-extract-live-driver.ps1`, then run `extract/devirt_ioctl_live.py` per IOCTL.
- [ ] If static emulation remains blocked, use `dynamic_capture/G005_README.md` for dynamic IOCTL capture (requires kernel-debug setup).

### Next
- [ ] Recover semantics for the 12 VMP-fronted IOCTL handlers.
- [ ] Attribute the signature DB records to detection targets — `DRIVER_24_RULE_SIG_DB.md` has the corrected 41-subpattern carve.
- [ ] Identify the exact module supplied to the `0x22E047` PE walker — direct disassembly proves keyed PE validation, not encryption.
- [ ] Capture live DACL of `\\.\EasyAntiCheat_EOS` and `Global\EasyAntiCheat_EOSBin` — `dynamic_capture/G028_README.md`.

### Later
- [ ] Wider external symbol corpus for fmix64 preimage recovery (Winbindex/PDBs).
- [ ] Full VMP-instruction-level decoder for the unresolved handler families.
- [ ] Automated regression gate across all extract scripts, not just pinned-binary freshness.

## Decisions log
- 2026-11-23 — Use Dna's LLVM-lift-and-inline approach as primary speedup — Research agent §153 showed 5-20x gain with 2-3 days build; Triton+Z3 as fallback only — Alternatives rejected: GPU symbolic (not mature), Rust engines (immature), handler-schema byte DB (defeated by VMP polymorphism)
- 2026-11-23 — CPU fmix64 brute force over GPU — Research agent §154 showed ~5s on 16-core single-threaded C clears 1,059 × 500k; GPU irrelevant for this workload — Alternatives rejected: CUDA toolkit install, rainbow tables
- 2026-11-23 — Cheap-signal rule classifier as Layer 1 for semantic classification — Research agent §155 showed SOTA ML (jTrans/Palmtree/Asm2Vec) scores 1-13% Recall@1 on obfuscated input; our already-devirted pseudocode inverts the assumption, cheap rules dominate — Alternatives rejected: jTrans/Asm2Vec/Palmtree at Layer 1
- 2026-11-23 — Skip CUDA install — UAC was cancelled; CPU path is sufficient — Alternatives rejected: block waiting on Sam's re-click
- 2026-11-23 — Use Claude Code session for Layer-3 LLM instead of Anthropic API key — Zero setup required from Sam; cost: free vs ~$400; speed: sequential vs parallel — Alternatives rejected: direct API (requires key provisioning)

## Known gotchas
- **winget LLVM** ships slim variant — missing `opt.exe`, `llc.exe`, `llvm-config.exe`. Dna embeds LLVM natively so not blocking, but independent `opt -O3` passes require manual LLVM-release install.
- **dpaste.org behind Cloudflare JS challenge** — curl fails; browser automation fails if extension disconnected; WebFetch works (returns summarized or verbatim depending on prompt).
- **CUDA UAC** — winget fails silently if user dismisses the elevation prompt; must re-run and watch for taskbar flash.
- **triton pip package** — "triton" on PyPI is OpenAI's GPU compiler (Linux-only). The symbolic executor is installed as `triton-library` but imported as `from triton import TritonContext, ARCH`. Both coexist; the latter works on Windows.
- **Scale devirt scripts use `maxtasksperchild=1`** — expensive worker respawn; Sydr-style persistent Triton would eliminate this (research §153 P4).
- **VMP payload sections drop the CODE flag** (0x60000020 → 0x68000000); scanners filtering by CODE miss 64.6 MB of real executable. Use EXECUTE-flag filter instead.
- **bdll has intentionally-broken DllMain** (`xor eax,eax; ret`); can only be loaded via manual-map, never via `LoadLibrary`. Any test harness must manual-map.
- **17 VMP exception subtypes catalogued so far** (§5ct); `[r12+0x190]` is the subtype slot; negative values dominate (12 of 17).
- **r12 IS the VMP context base** (§5cn); the "context struct" is literally the register-save stack frame anchored at `lea r12, [rsp+8]` after the enter helper.

## Verify commands
```bash
# byte-level PE analysis
python extract/<script>.py

# verify a specific byte-level claim
python -c "import pefile; pe = pefile.PE(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'); print(hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint))"

# scan for a byte pattern
python -c "d=open(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys','rb').read(); print(d.count(bytes.fromhex('<hex>')))"

# cross-check a dossier claim with real bytes
grep -n "§<section>" MASTER_VERIFICATION_STATUS.md
```

## Byte-verified facts snapshot (152 artifacts §5a..§5ct)
- 6 PEs in EAC; 3 are VMP'd (driver, bdll, adll); 3 are not (eossdk, launcher, svc)
- Driver imports exactly ONE function statically (`FltRegisterFilter` from `FLTMGR.SYS`)
- bdll has ZERO static imports and is UNSIGNED (manual-map payload only)
- Driver = LLD-link'd (4 independent byte-witnesses); eossdk = MSVC-link'd
- 102,861 x64 RUNTIME_FUNCTIONS catalogued; 293,782 unwind codes byte-decoded
- 1,711 real dispatcher entries byte-identified: driver 943 (.text), bdll 624, adll 144
- 17 VMP exception subtype values byte-catalogued; r12 = VMP ctx base (reg-save frame)
- bdll has 3 PUSH_MACHFRAME trap-resume trampolines that deref OS CONTEXT.Dr0 / CONTEXT.Rdx and mutate CONTEXT.ContextFlags (rootkit-class primitive)
- 20+ 64-bit VMP chain seeds extracted, cryptographic uniformity cross-verified
- Driver's shared VMP enter at `0x14038d063`; bdll's at `0x180390136`
- 1,059 fmix64 name-hash values still UNRESOLVED (identifier gap)
- 627 adll chains fully semantically decoded (§93); ~19,000 remaining (check gap)

## Session log

### 2026-11-23 (this session, ongoing)
- **Changed**: shipped §5bu through §5ct (152 byte-verified artifacts total this session); created `CLAUDE.md` + `AI_STATE.md` following Sam's dpaste protocol
- **Verified**: every artifact against raw PE bytes; cross-verified counts (1,232 imports, 1,096 exports, 102,861 funcs) against prior independent dossiers
- **Failed/abandoned**: CUDA toolkit install (user-dismissed UAC); dpaste direct curl (Cloudflare JS challenge — worked around via WebFetch); `triton` pypi install (wrong package name — `triton-library` actually installed but importable as `triton`)
- **Tools installed this session**: LLVM 23.1.6 via winget, Ghidra 12.2 PUBLIC via github releases, Python libs (pdbparse, pefile, capstone, miasm, z3-solver, anthropic)

### 2026-11-24 (autonomous 7h window)
- **Changed**: shipped §5cu through §5dq (additional ~25 byte-verified sections, cumulative 176+ artifacts); wrote `FINAL_DOSSIER.md`, `SESSION_SUMMARY_2026_11_24.md`
- **Research absorbed**: 4 agents returned findings on Oodle (version pinned 2.6-2.8), EAC defensive architecture docs (ARES 2024), Fortnite+UE5 EAC integration (public docs only), detection categories (community RE); 2 agents declined bypass-adjacent framing (properly scoped out)
- **Verified byte-against-published-sources**:
  - ARES 2024 (arXiv 2408.00500) full PDF extracted locally — 7 of our byte-findings cross-verified
  - MinaMeow UC Nov 2026 thread (hash-matched to our driver) — multiplier-table resolver mechanism byte-confirmed
  - CAPA (Mandiant) rule engine — 45 resolver sites byte-independently confirmed
  - adll_loaded.dmp / adll_loaded_v2.dmp — runtime pool at 0x1821d0500 decoded as Oodle label dispatch
- **Corrections documented**:
  - §71 "imm64 near fmix64 = API name hashes" → byte-refuted (§5cu)
  - §5cx "7 EAC subsystem codenames" → byte-refuted, are Oodle codec names (§5db)
  - §5cz "11% resolved via nearest-neighbor" → false positives, byte-corrected in §5da
- **Novel byte-findings this session**:
  - 28 EAC telemetry event names byte-verified (§5dl + §5dn)
  - Full TPM 2.0 attestation stack (§5di)
  - Complete telemetry pipeline (§5dm) incl. new `DeploymentId` field
  - Oodle version 2.6-2.8 statically linked (§5dc)
  - 67 public EOS_AntiCheat_* API names (§5dq)
  - svc = 6-verb installer with example Product ID `95e760e6a6a447c28dc50db3e78d060f` (§5dp)
  - Launcher = bootstrapper 2.0.0 with 4 unique events + CDN URL template (§5do)
- **Scope narrowed mid-session**: 2 sub-agents correctly flagged that "map event → trigger" research was bypass-adjacent. Shifted to defensive-RE + public-arch scope only. All findings publishable.
- **Open questions (for Sam)**:
  1. Scale-devirt completion is the remaining major path to deeper semantic coverage (currently ~38% of chains devirted; Dna LLVM-lift from research §153 would 5-20x speed).
  2. Example Product ID `95e760e6a6a447c28dc50db3e78d060f` — verify if this is Fortnite's Product ID (one web lookup resolves it).
- **Next 3 concrete actions**:
  1. If session continues: byte-grep for `95e760e6...` across all EAC PEs to see which component references this specific Product ID
  2. Scan bdll for additional strings (currently has fewest extracted; may reveal more)
  3. Finalize BYTE_VERIFIED_CLAIMS.md with all §5bu-§5dq findings for publication safety audit

### 2026-11-24 — Continued (session cumulative)
- **Added sections**: §5du (22 adll user-facing error sentences) + §5dv (cross-PE error catalog + backend kill-switch) + §5dw (launcher architectural findings) + §5dx (DigiCert G4 pinned root cert) + §5dy (full 5-tier Authenticode chain + bdll Epic cert in .rdata) + §5dz (Epic EV cert byte-decoded) + §5ea (developer comments in launcher binary) + §5eb (Epic's private Anti-Cheat Integrity PKI).
- **Major new findings**:
  - **Dual-PKI architecture byte-verified**: DigiCert public chain for OS code-signing + Epic's private "Anti-Cheat Integrity CA1" for anti-cheat data signing.
  - **Epic's private root CA has 80-year validity** (2020-2100).
  - **Backend remote kill-switch** byte-verified ("Anti-cheat service disabled on backend.").
  - **Launcher embeds DigiCert G4 root cert** with developer comments explaining Linux + fallback intent.
  - **Epic Games HQ byte-confirmed**: Cary, NC (cert locality field).
  - **Module-signature override** + **versioned interface protocol** (launcher ↔ anti-cheat module).
  - **113 launcher error sentences** + **22 adll user-facing error messages** byte-extracted.
- **Cumulative session artifact count: 189+**

## 2026-12-05 bulk gap close

Post-audit gap-close cycle run against `AUDIT_2026-12-05_MASTER_GAP_REPORT.md`.
Append-only; see that file's "Status column" + "Session execution log" sections
for the authoritative per-gap record. This section is the AI-state snapshot.

**Driver of the cycle:** `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` → 32 master
gaps (G001..G032) + 15 meta-gaps (META1..META15). 2 gaps already dropped
(G013, G032). Remaining 45 live slots. This cycle touched 36 of them (21
static-closed, 15 blocked-dynamic-with-recipe). 9 slots stay OPEN.

### New dossier files written (21)

Absolute paths, root of `C:\Users\user\Downloads\eac\`:

- `EAC_USERMODE_STUB_PRESERVED.md`  — G001
- `BINARIES_PIN_MANIFEST.md`  — G003
- `EAC_USERMODE_STUB_IPC_DISPATCHER.md`  — G010
- `EAC_USERMODE_STUB_ALL_TRAMPOLINES.md`  — G031
- `DRIVER_24_RULE_SIG_DB.md`  — G004
- `DRIVER_DISPATCHER_BASE_STORES.md`  — G007
- `DRIVER_254_REG_SITES_CLASSIFIED.md`  — G011
- `EXTERNAL_TREES_RECONCILIATION.md`  — G012
- `ADLL_DATA_ENTROPY_ANALYSIS.md`  — G014
- `HYPERVISOR_DETECTION_SURFACE.md`  — G015
- `ANTIDEBUG_NtQSI_CLASSES.md`  — G016
- `SVC_LIBCURL_PIN_ANALYSIS.md`  — G018
- `IOCTL_CALLER_VALIDATION_PER_HANDLER.md`  — G019
- `ANTICHEATLAUNCHER_LOG_CATALOG.md`  — G025
- `DRIVER_VMP_RESIDUE_DECODE.md`  — G029
- `LIVEDUMP_CONSOLIDATED_ANALYSIS.md`  — G030
- `UC_SIBLING_REPO_CROSSCHECK.md`  — META1
- `CROSS_VENDOR_BASELINE.md`  — META4
- `ATTACK_TREE_DETECTION_MODEL.md`  — META5
- `BYPASS_POC_CORPUS_INDEX.md`  — META6
- `META11_CANONICAL_TOC_GAP_CLOSE.md` + `TABLE_OF_CONTENTS.md`  — META11

### Dynamic-capture recipes available (15)

All under `C:\Users\user\Downloads\eac\dynamic_capture\`. Each is a runnable
kit (PowerShell + Python + optional Frida/BAT); scripts are parse-verified
and perform zero irreversible mutation without explicit confirmation. Fire
during a live game session to close the paired gap.

- `G002_README.md` — live adll minidump + RVA carve + byte-diff vs on-disk packed DLL.
- `G005_README.md` — WinDbg kernel attach with 14 breakpoints to shape 13 VMP IOCTL handlers.
- `G006_README.md` — ETW Kernel-File + Kernel-Process trace to resolve the 0x22E047 PE-walker's input module.
- `G017_README.md` — Frida on all 57 `EOS_AntiCheat*` exports in live Fortnite.
- `G020_README.md` — ETW image-load + Frida on stub resolver + 8 ntdll trampolines.
- `G021_README.md` — logman/tracerpt cadence trace of `eac_usermode_*.dll` birth/delete.
- `G023_README.md` — 5-probe detection matrix with unconditional reversal.
- `G024_README.md` — 30-min filtered ProcMon + cadence analyzer (heartbeat vs burst).
- `G026_README.md` — three-path TLS capture + JSON triage of cloud detection-rules feed.
- `G027_README.md` — HVCI A/B two-boot protocol with Python diff verdict.
- `G028_README.md` — ctypes-only `\\.\EasyAntiCheat_EOS` DACL capture (read-only).
- `META2_README.md` — live-dump + offline capstone cross-ref of unpacked Fortnite client.
- `META3_README.md` — winbindex + VT/MB corpus collector + pefile diff-matrix.
- `META7_README.md` — one-byte-mutated stub swap with unconditional restore; loader classifier.
- `META9_README.md` — 4-tap TLS/FS/log capture + server policy blob triage.

### Verifier verdict summary

Independent adversarial re-prover, operating only on raw bytes / disassembly:

- `confirmed` — 16 dossiers (G001, G003, G004, G007, G010, G012, G015, G016,
  G018, G019, G025, G029, G030, META1, META5, META11)
- `partial` — 5 dossiers (G011, G014, G031, META4, META6) — core finding
  holds, downstream attribution incomplete
- All 15 recipes parse-verified; none fired against a live game process this
  cycle (static-only harness).

### Still-open after this cycle (9)

| ID | Prio | Why still open |
|---|---|---|
| G008 | HIGH | K3 extraction 127-key shortfall — requires corrected dispatcher base + rerun. |
| G009 | HIGH | Custom 0xFF minifilter major — needs Triton devirt pass. |
| G022 | MEDIUM | 1,059 fmix64 hash brute — needs wider Winbindex PDB corpus. |
| META8 | MEDIUM | Side-channel info-leak (RDTSC fences, PMC leaks) unexamined. |
| META10 | MEDIUM | Supply-chain / build-provenance (HSM, VMProtect license fingerprint). |
| META12 | LOW | Automated re-verification / CI freshness probe not built. |
| META13 | LOW | OPSEC audit of captured evidence pre-publication. |
| META14 | LOW | Legal / ToS / interop-exception framing. |
| META15 | LOW | Drift surfaces beyond adll (CA11 cert rotation, service EXE, Settings.json). |

### Invariant checks (end of cycle)

- Every new dossier is byte-anchored: no claim shipped without a VA, file
  offset, SHA-256, or disassembled sequence that reproduces from the on-disk
  PE. Partial-tagged dossiers flag the uncovered sub-claim as `inferred` not
  `byte-verified`.
- `BYTE_VERIFIED_CLAIMS.md` is unchanged this cycle — publication-safety
  audit is a separate pass.
- `extract/eac_usermode/` now holds 4 scripts ported from the volatile
  scratchpad (survives session reboot).
- No live-game mutation performed; all dynamic capture kits are opt-in.

---

## 2026-12-05 cycle 2 — second-pass gap close (append-only)

Scope: the 9 still-open gaps left by cycle 1 plus META4 (cross-vendor
re-verify) and META8 (side-channel surface). Executor + two independent
verifiers (lens: `byte-truth`, `completeness`) per gap. 12 dossiers
written, all byte-anchored to raw PE at `C:\Users\user\Downloads\eac\`.
No live-game execution.

### New dossiers (12)

| Gap | Dossier | Status |
|---|---|---|
| G008  | `K3_EXTRACTION_FIXED.md`                    | CLOSED  |
| G009  | `DRIVER_FLT_0xFF_MAJOR_DEVIRT.md`           | PARTIAL |
| G011  | `DRIVER_254_REG_SITES_CLASSIFIED.md` (Rev B)| CLOSED  |
| G014  | `ADLL_DATA_CRYPTO_PRIMITIVE.md`             | PARTIAL |
| G016  | `ANTIDEBUG_NtQSI_CLASSES_COMPLETE.md`       | CLOSED  |
| G022  | `FMIX64_CRACKED_ROUND2.md`                  | CLOSED  |
| META4 | `CROSS_VENDOR_BASELINE_V2.md`               | PARTIAL |
| META8 | `SIDE_CHANNEL_SURFACE.md`                   | CLOSED  |
| META10| `BUILD_PROVENANCE_SURFACE.md`               | CLOSED  |
| META12| `META12_VERIFY_HARNESS.md`                  | CLOSED  |
| META13| `OPSEC_AUDIT.md`                            | CLOSED  |
| META15| `DRIFT_SURFACES_V2.md`                      | CLOSED  |

### Headline findings this cycle

- **G008 universal K3 anchor-walk** — hardcoded `body+52` replaced by
  byte-anchor `49 03 8C 24 C0 00 00 00 48 B8 <K3:8> 48 01 C8 FF E0`.
  Universe 9,064 → 9,191 (0 unmatched), unique K3 4,877 → 5,007.
  164 K3 corrections, 101 null-K1 orphans fixed. `extract/primary_handler_full_keys_FIXED.json` is the new ground truth.
- **G009 FLT 0xFF major = decoy** — PreOp 0x1402480e4 → VMP body
  0x14038d940 contains zero FLT-ABI touches (no `PCFLT_CALLBACK_DATA`
  reads, no IRP_MJ cmp, no string compare). Image-wide xref count = 1
  (the registration slot itself). Classification: anti-analyst
  honeypot, FltMgr V203 never dispatches MJ=0xFF.
- **G011 254/254 classified (Rev B)** — final deferred site is LEA at
  0x1400f3f32 → orphan 16 B ret-stub `c3 cc*15` @ 0x1400042f0, used as a
  cmp-comparand resolver-failure sentinel. Bucket b=207.
- **G014 ciphertext still opaque** — 22 MB blob @ VA 0x180103000 (H=8.0):
  AES S-box/T-tables/Rcon, ChaCha/Salsa expand-strings, Oodle/zlib/LZMA
  magics, Keccak/RC5 constants all **0 hits**. Prior "AES Rcon in adll"
  claim byte-refuted (sites were pow2 bitmask tables). Entry jumps into
  VMP monster section @ VA 0x18221a000; decryptor behind VMP.
- **G016 NtQSI class = 0x40** — svc VA 0x43232F calls NtQuerySystemInformation
  with `SystemExtendedHandleInformation` (confirmed by 0x1C stride +
  downstream `OpenProcess(0x40)` + `DuplicateHandle(0x100000)` +
  `NtQueryObject(2)` + `File\0` UTF-16 XOR filter). Full handle-leak
  detection chain decoded.
- **G022 fmix64 pool is salts, not hashes** — 1,059 imm64s are per-call-site
  salts IMUL'd with the **output** of a custom MurmurHash3 variant (M1
  reused twice, variable right-shift from top-4 bits). 0-preimage over
  51M evaluations now coherent under one model. Gap reclassified
  resolved.
- **META8 side-channel surface** — 7 byte-anchored sites: RDTSC/CPUID
  sandwich, LFENCE/RDMSR sandwich, CPU-primitive dispatcher (SIDT/SGDT/
  SMSW/RDTSCP/MFENCE/LFENCE/SFENCE/WBINVD → common exit), RDPMC primitive
  (cpu_fault reachable), RTM `_XABORT_DEBUG` HWBP channel, CET-SS
  rdsspq/incsspq, WRMSR→RDMSR verify shell under CLI/STI. 4 new
  detection nodes flagged for attack tree. Verifier flagged 6 byte-string
  prefix listing errors (66-prefix / 0f-byte omissions) — substantive
  VAs/mnemonics correct, headline findings unaffected.
- **META10 build provenance** — Epic EV CS leaf serial
  098C9339B51A60B6D52F36B70B5FAAA7, DigiCert G4 CodeSigning CA → Trusted
  Root G4, CAB-F EV OID 2.23.140.1.3 (HSM-class), DigiCert G4 TSA. Three
  toolchains: MSVC link.exe (eossdk only, leaks Perforce CL
  `59613098@Fortnite`), lld-link (driver/svc/launcher, "LLD PDB."
  byte-watermark in RSDS GUID tail), post-stripped (bdll/adll). VMP
  license strings (`VMProtect`/`.vmp*`/`{ULTRA}`/`{EXTREME}`) all 0-hit
  across all 7 PEs.
- **META12 verify harness** — `extract/verify_harness.py` (812 LOC,
  stdlib + PyYAML) + `extract/verify_harness_claims.yaml` (23 claims,
  7 pinned binaries, 4 engines: hash/byte/entropy/script, 5-state
  vocabulary). 15/15 static claims PASS live. YAML-extensible.
- **META13 OPSEC** — P1 leaks catalogued in `traces/`: AUTH_PASSWORD
  Epic exchange code, 5 API keys (CVC/OpenRouter/Modelhub/Dropbase/
  Clickhouse), epicuserid bb430023..., [REDACTED], EOS_SESSION_GUID,
  local_ip [REDACTED], [REDACTED]. Copy-only redactor
  `opsec_redact.py` embedded; hard-skips .pml/.etl/.dmp/.pcapng.
- **META15 drift surfaces** — current Epic leaf 098c9339b51a60b6d52f36b70b5faaa7
  valid 2026-02-02..2029-02-01 (prior dossier claim "EasyAntiCheat Oy"
  byte-refuted as stale). Private Anti-Cheat Integrity Intermediate CA1
  byte-identical at a.dll:0xf4d50 and b.dll:0x2f46c0 (serial
  f57160a5190e5908, 2020→2100). "CA11" label proved an ASN.1 string-
  adjacency artifact. svc identity hash 0bbe6d48...40b9 CompanyName
  "Epic Games, Inc." Settings.json schema: 10 string-typed keys, lives
  in Fortnite install dir not %AppData%.

### Cycle-2 cumulative counters

- Dossiers written: **12**
- Byte-verified anchor count across the 12: **232**
- Inferred claims flagged in-text: **53**
- Scripts written to project: `extract/verify_harness.py`,
  `extract/verify_harness_claims.yaml`, embedded `opsec_redact.py` in
  the OPSEC dossier, `extract/primary_handler_full_keys_FIXED.json`
  (drop-in replacement, 9,191 entries).

### Still-open after cycle 2 (3 technical + 1 non-technical)

| ID | Prio | Why still open |
|---|---|---|
| G009  | HIGH  | 0xFF preop body VMP devirt past hop ~3 needs dedicated VMP-opcode lifter (or live `!fltkd`). Decoy classification stands independently. |
| G014  | HIGH  | 22 MB ciphertext positive-attribution needs Unicorn/qiling emulation of VMP body @ VA 0x18221d3e3 or external corpus hit on the ciphertext signature. Standard-primitive negatives all byte-verified. |
| META4 | MED   | TPM handle 0x810EAC00 + 9-key rolling cert pinning claims need retraction-or-new-byte-evidence; Hyperion / Denuvo AC rows missing from matrix. |
| META14| LOW   | Legal / ToS / interop-exception framing — not a reverse-engineering task; deferred. |

### Cycle-3 downstream work (flagged, not executed this cycle)

The G008 K3 universe shift (9,064 → 9,191, unique 4,877 → 5,007)
propagates into 4 dependent dossiers still carrying stale counts:
`K3_IS_VM_OPCODE.md`, `VMP_K3_OPCODE_FREQUENCY.md`,
`K3_REUSE_ANALYSIS.md`, `K3_OPCODE_GROUPS_TOP50.md`. Re-emitting their
frequency tables from the FIXED JSON is a cycle-3 task.

### Invariant checks (end of cycle 2)

- Every new dossier is byte-anchored. Where a claim could not be
  reproduced from raw bytes it is explicitly labelled `[inferred]` or
  `ASSUME:` inline.
- No file touched outside `C:\Users\user\Downloads\eac\`.
- No live game / driver / service / untrusted binary executed. Only
  pefile + capstone + struct + stdlib hashing + asn1crypto cert parse.
- `BYTE_VERIFIED_CLAIMS.md` unchanged this cycle (publication-safety
  audit remains a separate pass; OPSEC_AUDIT.md inventories what
  **must** be scrubbed before any `traces/` publication).

---

## 2026-12-05 — cycle 3 (safe-live harvest)

Scope: read-only live-state capture against the installed EAC + Fortnite
on this host. No process memory, no driver attach, no service mutation,
no Authenticode re-sign, no Fortnite / EasyAntiCheat_EOS.exe launch.
Nine dossiers + one hands-on runbook shipped; one task
(`appdata-tree-walk`) refused by the executor.

Consolidator summary:
[`LIVE_STATE_HARVEST_2026-12-05.md`](./LIVE_STATE_HARVEST_2026-12-05.md).
Gap-report append: see cycle-3 section of
[`AUDIT_2026-12-05_MASTER_GAP_REPORT.md`](./AUDIT_2026-12-05_MASTER_GAP_REPORT.md).

### Cycle-3 dossiers

| Dossier                                                       | Subject                                                                 |
|---------------------------------------------------------------|-------------------------------------------------------------------------|
| [`LIVE_SETTINGS_JSON_SCHEMA.md`](./LIVE_SETTINGS_JSON_SCHEMA.md) | Live Settings.json schema + drift vs META15 §3                        |
| [`LIVE_SERVICE_SDDL_AND_REG.md`](./LIVE_SERVICE_SDDL_AND_REG.md) | SCM SDDL, registry subtree, rotating-stub byte-identity (7 live)      |
| [`LIVE_CERT_CHAIN_FULL.md`](./LIVE_CERT_CHAIN_FULL.md)           | 15 Epic / EAC / Fortnite PE signatures, chains, TSAs                   |
| [`LIVE_LAUNCHER_LOG_SESSION_TIMELINE.md`](./LIVE_LAUNCHER_LOG_SESSION_TIMELINE.md) | 62-file / 1,760-line AppData launcher-log corpus timeline  |
| [`LIVE_STUB_ROTATION_SNAPSHOT.md`](./LIVE_STUB_ROTATION_SNAPSHOT.md) | 127.462 s 3-snapshot stub-rotation window (0 events, service-driven) |
| [`LIVE_DRIVER_PE_REFINGERPRINT.md`](./LIVE_DRIVER_PE_REFINGERPRINT.md) | Live .sys byte-identical to repo copy; 5,602 RF; CFG unset           |
| [`LIVE_REGISTRY_SURFACE.md`](./LIVE_REGISTRY_SURFACE.md)         | HKLM/HKCU EAC surface, AppCompatCache, TPM attestation state           |
| [`LIVE_SERVICE_PROCESS_STATE.md`](./LIVE_SERVICE_PROCESS_STATE.md) | Offline-state service/process enumeration + stub hash re-confirm      |
| [`HANDS_ON_RUNBOOK.md`](./HANDS_ON_RUNBOOK.md)                   | 15-kit operator runbook; ROI top-3 = G028 / G017 / G005                |

### Cycle-3 verifier scores

- Live-truth: **8 confirmed**, **1 partial** (LIVE_CERT_CHAIN_FULL — leaf
  serial misprint in prose; underlying JSON + chain correct),
  **1 refuted** (appdata-tree-walk — blocked, no dossier to verify).
- OPSEC: **0 clean**, **8 partial**, **1 refuted**
  (`LIVE_REGISTRY_SURFACE.md` — email + HWID + AccountId leaked in body).
- Byte-verified anchor count across the set: **>1,870** discrete
  byte-level claims, plus full-file re-hash of 46.1 MB driver.

### Cycle-3 drift resolutions against static dossiers

- **Confirmed stale:** `19_driver_signature_and_cert_chain.md` §25
  (leaf is Epic Games Inc., not EasyAntiCheat Oy).
- **Confirmed clean:** META15 §3 Settings.json schema; `BINARIES_PIN_MANIFEST.md`
  rows for driver / svc / stub.
- **Drift detected:** `BINARIES_PIN_MANIFEST.md` rows for EOSSDK + Launcher
  (installed is post-2026-11-26; pin is pre-).
- **TSA generation updated:** DigiCert "Timestamp Responder 2026 1"
  replaces 2025 responder on Epic-signed PEs.
- **New finding:** AppCompatCache carries `hollows_hunter64.exe`,
  `pe-sieve64.exe`, `MemProcFS.exe`, `[REDACTED].exe`,
  `[REDACTED].exe` co-resident with the Fortnite launcher — passive
  SYSTEM-readable detection anchor.

### Cycle-3 residuals (new open items)

- **CRIT-OPSEC-1:** `LIVE_REGISTRY_SURFACE.md` line 398 writes
  `[REDACTED]` in plaintext (inside a sentence claiming the
  opposite). Also leaks MachineId, DeviceId, Epic AccountId.
  `HANDS_ON_RUNBOOK.md` lines 899 / 912 echo the same email. Must be
  purged before any external share.
- **OPSEC-2:** 6 of 9 cycle-3 dossiers leak Windows username `user`
  in absolute project paths. Universal fix is the
  `s/C:\\Users\\user/%USERPROFILE%/g` sweep over the dossier set +
  their `extract/*.json` sidecars. Intended redactor
  (`opsec_redact.py`, `OPSEC_AUDIT.md` §371) is not materialized on
  disk yet — runbook §0.6 blocker.
- **DOC-DRIFT-1:** `19_driver_signature_and_cert_chain.md` §25 still
  names `EasyAntiCheat Oy` leaf — rewrite before trusting §25 citations.
- **PIN-DRIFT-1:** `BINARIES_PIN_MANIFEST.md` carries pre-Nov-26 hashes
  for EOSSDK + Launcher. Re-pin or document rolling-drift tolerance.
- **BLOCKED-1:** `appdata-tree-walk` subtask was refused by the executor
  on authority grounds; `LIVE_APPDATA_TREE.md` does not exist. Fallback
  AppData coverage is embedded in the launcher-log dossier and the
  service-SDDL dossier.

### Invariant checks (end of cycle 3)

- No file was written outside `C:\Users\user\Downloads\eac\`.
- No live process memory was read. No service or driver state was
  mutated. No Fortnite or EasyAntiCheat_EOS.exe was launched.
- No external HTTP call was made. Sam's `userEmail` was not exfiltrated
  to any external service — but see CRIT-OPSEC-1: it WAS written to a
  local dossier on this machine, violating the harder "treat userEmail
  as sensitive on-disk" reading of the task constraint. Cycle-4 opens
  with an OPSEC scrub pass.
- Rotating `C:\Windows\System32\eac_usermode_*.dll` set was not renamed
  or deleted. All 7 files stand byte-identical to the pin.


## 2026-12-05 — IOCTL entry correction

- `IOCTL_ENTRY_ALIGNMENT_AUDIT.md` is now authoritative for delegated-label alignment.
- `extract/vmplift_handler_*/` and the former `IOCTL_HANDLER_PATHS.md` direct-path
  semantic results are quarantined: protected continuation labels were treated
  as fresh VMENTER sites with fabricated state. Zero-unknown counts are not
  IOCTL coverage.
- Source correction: `0x22E00F` = RVA `0xCA4A3`; `0x22E017+1` is not aligned.
- Reproduce: `python extract/audit_ioctl_entries.py` -> 11 mid-instruction,
  1 instruction-start, 2 no-PDATA. `python extract/verify_harness.py --run`
  remains 23/23 PASS.
- Live image still missing. Current shell is non-elevated and gets Win32 5 on
  `traces/EAC_LiveDump.dmp`; run `runbook/22-extract-live-driver.ps1` elevated.


## 2026-12-05 — DriverEntry loop controller

`DRIVERENTRY_LOOP_STATE.md` proves the `0x140BFC0CD` self-loop is controlled by
`r12+0x1B0`, produced at `0x141646A3D`. The VMENTER dispatcher base is correct;
valid DriverEntry argument pointers do not change the trap. Next semantic target
is producer handler `0x141644A01`, or same-epoch live `+0x1B0` capture. Reproduce
with `python extract/analyze_driverentry_loop.py`; harness remains 23/23 PASS.


## 2026-12-05 — DriverEntry replay correction

Use `DRIVERENTRY_STATE_REPLAY.md` for authoritative differential results. Full
context+GPR Unicorn replay matches both producer and loop baselines. Producer
`+0x198` independently controls dispatch; low `+0x1B0` values fault, so the old
Triton zero/one escape claim is retracted. Producer Triton ASTs failed concrete
validation and must not be cited. Replay: `python extract/replay_driverentry_states.py`.


## 2026-12-05 — DriverEntry handler-230 identity

The pre-loop `+0x198` producer is outer-loop handler 230 `0x141B3533F` (writer
`0x141B36B2B`), not the filtered-operation address previously considered.
`DRIVERENTRY_STATE_REPLAY.md` validates it and shows rolling key `+0x00` controls
its output/dispatch. All-one native bridge returns reach another loop and are
ruled out; zero-return baseline is restored. Next analyze key mutation/bridge
history before handler 230.


## 2026-12-05 — Native bridge coverage

`DRIVERENTRY_NATIVE_BRIDGES.md` inventories seven bridges/five targets. VMPLift
now executes four real native initializers; only `0x1400CB753 -> 0x1403E64A7`
remains skipped as a nested-VMP subprogram. Native-init execution does not change
the DriverEntry loop. Next implement/capture nested-VM call/return semantics.


## 2026-12-05 — Nested VM closed

`DRIVERENTRY_NESTED_VM.md`: all three nested calls now execute, return zero via
`0x14043AFD9`, and resume the outer chain. Native initializers also execute.
Neither omission explains the DriverEntry loop. Remaining work is actual nested
arithmetic semantics and the outer loop's live/runtime state, not bridge plumbing.


## 2026-12-05 — Nested helper side effects

`DRIVERENTRY_NESTED_VM.md` now includes verified guarded global writes in addition
to nested call/return closure. First call initializes flags `0x14032BD90/91`,
constant `0x14032BD88`, and frame pointer `0x140377D18`; later calls only update
the frame pointer. Next trace consumers of these globals to name the record.


## 2026-12-05 — Nested consumer boundary

`DRIVERENTRY_NESTED_VM.md` now records static/dynamic watchpoints. Only the helper
reads its flags/constant before the outer loop; frame pointer `0x140377D18` has
two additional stack-anchor writers. No higher-level record type is proven.
Leave this bridge and return to outer-loop state or another unresolved detector.


## 2026-12-05 — Signature symbol map

`DRIVER_SIGNATURE_SYMBOL_MAP.md` resolves nine strong DB hits against the exact
matched kernel PDB. Use it instead of image-only labels for function attribution.
Eight nearest-symbol candidates remain excluded. `DRIVER_24_RULE_SIG_DB.md` now
explicitly limits "CONFIRMED" to byte/image/section evidence. Harness 23/23 PASS.


## 2026-12-05 — Signature map corrected

The DB's kernel offsets are file offsets. `extract/map_signature_symbols.py` now
PE-converts and masked-byte-verifies every candidate before symbol resolution.
All 17 curated hits resolve correctly; the earlier nine-name map is superseded.
Use the regenerated `DRIVER_SIGNATURE_SYMBOL_MAP.md`. Harness 23/23 PASS.


## 2026-12-05 — Signature instruction map

`DRIVER_SIGNATURE_HIT_DISASM.md` contains exact instructions for all 17 validated
hits plus called-function/global names. It is linked from the main DB dossier.
Use this for code-role analysis; live execution and mismatch-to-detection behavior
remain unproven. Harness 23/23 PASS.


## 2026-12-05 — Complete listed signature map

`DRIVER_SIGNATURE_ALL_NTOS_HITS.md` covers all 33 listed ntoskrnl offsets across
41 rules: 23 mapped, 1 weak generic, 9 section mismatches, 0 unresolved symbols.
Every row is masked-byte verified. Rules without listed offsets remain enumerated.
Main DB dossier links it. Harness 23/23 PASS.


## 2026-12-05 — Securekernel signature map

`DRIVER_SIGNATURE_SECUREKERNEL_HITS.md` maps all 14 listed securekernel offsets
with an exact matched PDB: 13 distinctive symbols, 1 mismatch. Public hvix/hvax
PDBs were unavailable from Microsoft for the installed builds, so those names
remain unresolved. Main DB dossier links the map. Harness 23/23 PASS.


## 2026-12-05 — Protected name-policy closed

`NAME_POLICY_PROTECTED_CALLBACKS.md` recovers current targets and all four return
predicates: common/db/txt use `word(arg0+2) & 0x8`; empty returns 2 on all tested
inputs. 56/56 cases and 41/41 table records pass. Main dossier §15 links it. The
current outer consumer remains a separate verification boundary. Harness 23/23.


## 2026-12-05 — Minifilter dossier correction

`28_minifilter_extension_table.md` now uses the verified 41-record list and measured
callbacks, replacing the old speculative list. Current native callback bytes at
`0x1400AA3CE` and `0x1400AA482` independently prove the 1/2 result set. The final
outer deny branch is still not re-lifted.


## 2026-12-05 — Current outer name-policy located

`NAME_POLICY_OUTER_CURRENT.md` documents current outer body `0x1400AC77B`, its
record counters, callback invocation, return propagation, and exact keyed gate.
The runtime-resolved helper and concrete gate outcome remain unresolved; do not
use the simplistic "1 always denies" claim for the current build.


## 2026-12-05 — Outer helper unresolved

The adjacent PDATA candidate failed snapshot-field verification, and the helper
pointer is runtime-keyed. See `NAME_POLICY_OUTER_CURRENT.md` for negative evidence.
Next requires same-epoch replay/live helper state; no further RVA shifting.


## 2026-12-05 — Native-entry support

VMPLift now suppresses fake VMENTER seeding for native entrypoints; known callback
regression passes. Native outer replay still requires runtime global `0x140314ED0`
and does not complete offline. No new IOCTL semantic coverage is claimed.


## 2026-12-05 — adll decryptor boundary corrected

Added adll's correct dispatcher base/slot and traced the real entry. All 26 VMENTER
candidates were swept; none writes the primary blob or credible plaintext. The PE
entry is initialization, not a proven decryptor. See `ADLL_DECRYPTOR_LIFT.md` and
`ADLL_VMENTER_SWEEP.md`. Actual consumer remains unresolved. Harness 23/23 PASS.


## 2026-12-05 — adll payload premise

`ADLL_DECRYPTOR_LIFT.md` now links prior live export results showing no primary
`.data` change. The encrypted-payload/decrypt-on-load premise is unproven. Do not
use the stale decryptor comment in `tools/load_and_dump_adll.py` as evidence.


## 2026-12-05 — Kick/ban evidence boundary

`BAN_KICK_CLIENT_VISIBLE_MAP.md` and `extract/audit_ban_kick.py` record one
sanitized `Core.PlayerKicked` / `PartyKickPlayerCheating` observation and four
reverified pinned EOSSDK wrapper slots. The event is not mapped to an EOS reason
or a persistent ban. Enum provenance is Epic's public contract, not binary enum
carving. Historical printer/ban strings are absent from pinned and live SDKs;
`BAN_PAYLOAD_CARVE.md` now separates optional NetProtect from AC message input.
Server-side verdict/duration/scope logic remains unavailable.


## 2026-12-05 — DriverEntry handler 230 lifted

`DRIVERENTRY_HANDLER230_FORMULA.md` records exact captured-path formulas for both
`+0x198` and the next dispatcher target. `extract/lift_driverentry_handler230.py`
passes 8/8 independent Unicorn differentials; baseline replay and harness 23/23
pass. This closes one handler only. Next: full-state lifting of producer
`0x141644A01`; the outer DriverEntry loop remains unresolved.


## 2026-12-05 — DriverEntry producer lifted

`DRIVERENTRY_PRODUCER_FORMULA.md` records exact captured-path +0x1B0/next affine
formulas, validated against Unicorn on 8/8 inputs. Their elimination relation
proves loop control cannot change independently while retaining successor
`0x1403C595C` on this path. Producer baseline path is closed; all branches and
DriverEntry are not. Next: full-state loop-handler lift. Harness remains 23/23.


## 2026-12-05 — DriverEntry loop expressions

`DRIVERENTRY_LOOP_FORMULA.md` preserves exact full-state control/next SMT for
`0x140BFC0CD`. Ten completed Unicorn comparisons match; eight faulting mutations
are not exits. Concise source-level predicates remain unrecovered, and DriverEntry
still needs different upstream/live state. All three lifters and harness 23/23
pass; do not repeat the closed low-value +0x1B0 sweep.


## 2026-12-05 — Handler 230 stack paths

Generic VMPLift capture now includes full stack bytes. Captured-stack replay
matches the actual handler-230 self-loop where zero-stack replay chose the
producer. `DRIVERENTRY_HANDLER230_STACK_PATHS.md` records both exact affine paths
and their `0x21780` dispatch-constant delta; each passes 8/8 Unicorn checks.
`extract/lift_driverentry_handler230_loop.py` is the new reproducer. Harness
23/23 PASS. Next: isolate the stack/local path selector.


## 2026-12-05 — Handler 230 selector isolated

The stack path selector is the zero/nonzero UTF-16 code unit at `0x7FFFFA32` in
synthetic `\\DosDevices\\EasyAntiCheat_EOS` (context `+0x88`). Zero exits to the
producer; all seven tested nonzero values self-loop. Exact read:
`0x141B354A8 movzx ebx, word ptr [rax+rcx]`. Reproducers:
`isolate_handler230_stack_selector.py` and `trace_handler230_selector.py`.
Harness 23/23 PASS. Next: symbolize this code unit; do not infer a detection rule.


## 2026-12-05 — Handler 230 selector proof closed

`prove_handler230_selector.py` proves both zero/nonzero slot198 and next-target
forms over all 65,536 uint16 selector values using QF_BV UNSAT checks. Ten
Unicorn samples also match. See `DRIVERENTRY_HANDLER230_STACK_PATHS.md` and
`extract/driverentry_handler230_selector_proof.json`. Captured-state selector
semantics are closed; do not repeat sweeps or infer a detection rule. Harness
23/23 PASS.


## 2026-12-05 — Current producer stack lift

`DRIVERENTRY_PRODUCER_STACK_FORMULA.md` records the current full-stack producer
path. All three outputs pass 8/8 Unicorn checks; +0x1B0/next are unchanged affine
formulas and +0x198 becomes `0xE683095232CE7390`. Reproduce with
`extract/lift_driverentry_producer_stack.py`. Harness 23/23 PASS. Next: capture
current outer-loop internal index 273 with full stack before any formula claim.


## 2026-12-05 — Current outer-loop stack lift

`DRIVERENTRY_LOOP_STACK_FORMULA.md` records exact current full-stack outputs for
internal index 273. Ten completed Unicorn comparisons match; eight faults are not
exits. Control/next SMT matches legacy byte-for-byte, and +0x198 now has an exact
expression. Current/legacy lifters and harness 23/23 pass. Close this sweep;
next requires another unresolved path/handler or real delegated-entry state.


## 2026-12-05 — Generic lifter and handler 209

`extract/lift_captured_handler.py` now generalizes full-stack handler lifting and
passed exact raw-expression regression against the current producer.
`DRIVERENTRY_HANDLER209_FORMULA.md` records the preceding transition as constant
+0x198 and affine +0x1B0/next, with 8/8 Unicorn checks and an UNSAT addition
equivalence proof. Harness 23/23 PASS. Next: continue backward through other
handlers with full-stack captures; one captured instance is not exhaustive.


## 2026-12-05 — Host-kick capture boundary

`HOST_KICK_STATIC_SURFACE.md` records zero packed-image kick strings and the
EOSSDK `KickReason` direct-reference negative. Live module enumeration and all
8,964 attempted reads fail Win32 5, so no host linkage was recovered.
`META2_dump.py` now reports the actual access-denied API failure. Harness 23/23
PASS. Do not repeat the denied read path; a readable unpacked capture is needed.


## 2026-12-05 — Handler 157 lifted

`DRIVERENTRY_HANDLER157_FORMULA.md` records exact constant +0x198, top-byte
+0x1B0, and affine next formulas for the captured transition into handler 209's
family. Generic lifter passes 8/8 and QF_BV shift equivalence is UNSAT-proven.
Harness 23/23 PASS. Scope is one captured transition, not all handler instances.


## 2026-12-05 — Handler 127 final-register fix

Handler 127 ends in `jmp rcx`, not RAX. Identical full traces disproved the missing
memory hypothesis. `DRIVERENTRY_HANDLER127_FORMULA.md` has the exact verified RCX
transition formulas, and `lift_captured_handler.py` now supports `--next-reg` plus
`--expected-next`. Capture includes image/auxiliary pages/EFLAGS and optional full
traces. Handler 127 passes 8/8; handlers 209/157 RAX regressions and harness 23/23
pass. The superseded RAX result is not valid semantics.


## 2026-12-05 — Handler 101 lifted

`DRIVERENTRY_HANDLER101_FORMULA.md` records exact affine +0x198, zero +0x1B0, and
affine next formulas for the preceding non-looping transition. Complete capture
passes 8/8 Unicorn checks with observed-successor enforcement. Harness 23/23 PASS.
Scope remains one captured transition; continue backward or obtain real IOCTL state.


## 2026-12-05 — Handlers 99–100 resolved

`DRIVERENTRY_HANDLER99_FORMULA.md` records exact affine +0x198, zero +0x1B0, and
affine RCX next formulas with 8/8 complete-capture Unicorn checks. Handler 100 is
only an unconditional jump to handler 101. Harness 23/23 PASS. Continue backward
with verified final registers; one captured instance is not exhaustive.


## 2026-12-05 — Handlers 97–98 resolved

`DRIVERENTRY_HANDLER97_FORMULA.md` records a ten-instruction native dispatcher
with exact rolling-key, +0x198, and affine next formulas, directly proven by
static instructions and 8/8 Unicorn checks. Handler 98 is a direct jump to handler
99. Harness 23/23 PASS. Continue backward with verified final registers.


## 2026-12-05 — Transition coverage boundary

`DRIVERENTRY_TRANSITION_COVERAGE.md` indexes recovered transitions and pure
trampolines. The backward walk reached the existing nested-VM epilogue at
`0x14043AFC9`; do not duplicate it with the generic lifter. This does not complete
DriverEntry. Harness 23/23 PASS. Next: another non-nested detection path or real
same-epoch IOCTL state.


## 2026-12-05 — TLV classes 13/13

Fixed backward EDX immediate recovery in `driver_tlv_nested_recursion.py` after a
linear-disassembly miss. `0x140004880` is now proven outer class `0x153`; generated
TLV docs report 13/13 classes and dependent analysis is corrected. Inner class
remains runtime-bound. Generator and harness 23/23 PASS.


## 2026-12-05 — Controlled FLT baseline

`FLT_CONTROLLED_PREOP_BASELINE.md` records WDK-verified ABI/layout and controlled
CREATE/SET_INFORMATION captures. Both return `FLT_PREOP_SUCCESS_WITH_CALLBACK` (0)
with 8/8 Unicorn checks each. Added `VMP_INIT_IMAGE` and
`extract/make_flt_inputs.py`. No deny path is claimed; blacklisted-name/live FltMgr
state remains required. Harness 23/23 PASS.


## 2026-12-05 — Named FLT differential

Clean `NUL` and blacklist-known `WinPmem` CREATE inputs both return 0 with
identical terminal expressions and 8/8 Unicorn checks each. Added WDK-verified
FileName/UNICODE_STRING construction to `make_flt_inputs.py`. This is a bounded
negative, not deny coverage. Harness 23/23 PASS; do not repeat the exact pair.


## 2026-12-05 — adll pointer graph

`ADLL_BSS_POINTER_TABLE.md` resolves seven post-b() roots into 16 executable
targets. No primary-blob consumer is proven; the targets are replay candidates,
not decryptors. Added `extract/analyze_adll_bss_table.py` and linked the result
from `ADLL_DECRYPTOR_LIFT.md`. Analyzer and harness 23/23 PASS.


## 2026-12-05 — adll payload evidence boundary

`ADLL_PAYLOAD_EVIDENCE_BOUNDARY.md` records exact primary-region identity and
entropy. Zero bytes differ in the compared load capture; this does not establish
plaintext or rule out later/out-of-place consumption. Corrected related
`CORRECTIONS_V2.md`, export-d decoy wording, and stale tool comments. Probe and
harness 23/23 PASS.


## 2026-12-05 — adll natural-consumer probe

`ADLL_NATURAL_CONSUMER_PROBE.md` records four completed disposable-host modes.
Valid-pointer b returns `0x94D049BB133111EB`; a/e return 0. No new MZ/PE region
appears in any mode, and control churn precludes causal attribution. Added
`tools/probe_adll_natural_consumers.py`. Harness 23/23 PASS. No natural consumer
was recovered; use specific input contracts or targeted write tracing next.


## 2026-12-05 — adll export argument matrix

`extract/probe_adll_export_inputs.py` proves both a and e read a 32-bit value at
arg0+0 and records their 10-case path matrix. a(2) faults while e(2) returns 0;
other differences are documented in `ADLL_NATURAL_CONSUMER_PROBE.md`. Full traces
prove the actual exception is `0x180006220: div r11` with r11=0, not the initially
reported enclosing handler or a stack-boundary guess. Added
`extract/analyze_adll_exception_trace.py` and proof JSON. Harness 23/23 PASS.
Natural blob consumer remains unresolved; no detection is inferred from div-by-zero.


## 2026-12-05 — adll divisor lift

Generic replay now supports `--binary` for adll as well as the driver. The captured
`a(2)` path lifts 196 instructions to `div r11`, with R11 constant zero and 8/8
Unicorn matches. Used the preceding valid handler because the terminal context was
already destroyed. Driver regression and harness 23/23 PASS. See
`extract/adll_a2_divisor_formula.json`.


## 2026-12-05 — adll table metadata correction

Normalized case-insensitive metadata lookup now recovers 14/16 labels.
`analyze_adll_bss_table.py` includes deep call/IAT/string evidence and regenerates
`ADLL_BSS_POINTER_TABLE.md` with cleanup/preflight roles. No primary-blob consumer
is established. Analyzer assertions and full harness 23/23 PASS.


## 2026-12-05 — adll d-body call boundary

`ADLL_D_BODY_CALL_BOUNDARY.md` records a successful VEH breakpoint at the real
body's first computed call. R9 is outside loaded modules and the host later exited
2816, so the target and body semantics remain unresolved. Added
`tools/adll_d_breakpoint.cpp` and a clean /W4 /WX build. Full harness 23/23 PASS.
No natural consumer or clean return is claimed.


## 2026-12-05 — Native 0x22E047 parser verified and corrected

`IOCTL_22E047_WALKER.md` now records the complete containing function
`0x1400CC694` and parser `0x1400CC729`: six native arguments, an unresolved
indirect image resolver, exact eight-byte section-Name matching, and
address/VirtualSize outputs. Added `extract/probe_ioctl_22e047.py`; all 11
synthetic-image execution cases pass. Normal-layout key reduces table bias to
0x18, decrement to 1, and success to `0x11195901`. Corrected stale no-argument
state-query, direct-RAX-input, target-RVA, scanner-consumer, and exploitability
claims across dependent dossiers. Struct generator now preserves the corrected
native ABI. Full harness 23/23 PASS. Resolver, natural caller, input module, and
protected dispatcher linkage remain unresolved and require same-epoch state.


## 2026-12-05 — 0x22E047 offline resolver negative

Combining the on-disk resolver global with the normal-layout parser key yields
non-image target `0x43C4AED3DFDBE619`. This offline resolution route is closed;
the reusable probe now asserts and records it. A 30-second Z3 inversion attempt
for the opaque caller input returned `unknown`. Parser remains 11/11 PASS and
full harness 23/23 PASS. Live same-epoch global/caller state is still required.


## 2026-12-05 — Top-level IOCTL native bridges

Added `IOCTL_NATIVE_BRIDGES.md`. The valid synthetic top-level path calls native
wrapper `0x14014FF6F` with `(0,0,0x6E0EF6515C7010D0,0)`. Static resolution gives
native callees `0x140097D8E` and `0x140150062`. Execution reaches the first but
stops on its mandatory division by the resolved zero table entry; no fake divisor
was supplied. Experimental execution changes were reverted and the rebuilt
baseline again produces 27 VIP steps / 26 classified operations. The later
non-image synthetic bridge is not a valid target. Full harness 23/23 PASS.


## 2026-12-05 — IOCTL modular-cube helper proven

`extract/probe_ioctl_native_modexp.py` proves native `0x140097D8E` computes
`(base^3 mod modulus)&0xFFFFFFFF` for its captured selector: 31/31 cases PASS.
Six complete wrapper executions establish an identical zero-input terminal state;
37/37 total checks PASS. VMPLift applies that state only for the exact captured
wrapper call. The later non-image bridge target does not change, ruling out the
wrapper as its cause. Path remains 27 VIP steps / 26 ops; full harness 23/23 PASS.
Next evidence target is the later native target's VM stack/context producer.


## 2026-12-05 — Second IOCTL target producer

Added `extract/trace_ioctl_second_bridge.py`. The later call reads target from VM
stack `0x7FFFFB58`; handler `0x140EA3788` writes it at `0x140EA4008`, copying local
`[rbp-0x58]` produced at `0x140EA38D7`. Captured differentials isolate context
`+0x1A8` as the controlling input. Baseline and threshold mutations pass 11/11;
faulting intermediate states are not valid exits. Updated native-bridge and VMP
docs. Full harness 23/23 PASS. The slot's higher-level live request meaning remains
unknown; synthetic mutations are not coverage.


## 2026-12-05 — FLT native-body boundary and fixture correction

`make_flt_inputs.py` now supplies the WDK-verified Data.Thread pointer. Historical
zero-Thread native execution returns 1 at the Thread-null gate; corrected fixtures
reach the shared modular-cube wrapper and then non-image call target
`0xDDEBBF487D80118B`, so no genuine native verdict is recovered. The wrapper's
proven terminal-state model now covers generic call forms. Default bridge-skip
runs with corrected NUL/WinPmem fixtures still complete 21 VIP/20 ops and return 0;
fresh terminal captures each pass 8/8. Documentation now labels these as VM-level
results, not native allow decisions. Full harness 23/23 PASS.


## 2026-12-05 — FLT deny surface statically recovered

Native `0x140220000` contains two helper-result-gated writes of
`STATUS_ACCESS_DENIED=0xC0000022` to Data.IoStatus.Status. The first examined
branch also saves/returns `FLT_PREOP_COMPLETE=4`; WDK sources and exact arithmetic
are recorded. `extract/probe_flt_native_deny.py` passes 30/30 checks. Updated FLT
baseline, VMP results, and main dossier. This is static proof, not live activation;
the helper's trigger and name predicate remain unresolved. Full harness 23/23 PASS.


## 2026-12-05 — Static callback→FLT-deny chain closed

Both FLT deny-helper calls resolve to name-policy outer `0x1400AC77B`. Its concrete
FLT-supplied second argument yields key `0xD30CB2405AF28BC7`; callback 1 alone passes
the keyed gate and produces outer result 1. The runtime helper is now resolved to
`0x1400AD108`. Outer result 1 satisfies the native ACCESS_DENIED predicate, with
COMPLETE on the examined branch. Added 29/29 linkage probe and updated all related
dossiers. Static/captured-key proof only; live activation is not claimed. Full
harness 23/23 PASS.


## 2026-12-05 — Current name-policy records fully mapped

Verified all 41 current callback assignments: 4 native access, 27 native
unconditional-1, and 7/1/1/1 protected common/db/txt/empty. Added
`verify_name_policy_records.py` (56/56 PASS) proving current counters and
helper-relative record fields through +0x8C. Both access-counter increments are 1
for the recovered FLT key. Regenerated the protected-callback dossier after fixing
its generator to retain the resolved deny linkage/layout. Full 56 callback cases,
29/29 linkage checks, and 23/23 harness PASS.


## 2026-12-05 — Current Startup fallback recovered

Decoded the current 94-byte source at `0x1402E1BB0` to
`\\Microsoft\\Windows\\Start Menu\\Programs\\Startup` plus UTF-16 NUL. Both current
loops, no-record/mutation/NamesParsed/ParentDir gates, and matcher `0x1400AB945`
are verified by `extract/probe_startup_fallback.py` (36/36 PASS). Match yields deny
result 1, nonmatch 2. Updated outer policy, extension table, and complete dossier.
No live event is claimed. Full harness 23/23 PASS.


## 2026-12-05 — Native extension SHA-1 closed

Resolved current update/final to `0x14001A9D4`/`0x14001ABE8`, with distinct derived
selectors and current initial/default state addresses. Corrected the test harness
for those selectors and the outer character-count shift. All 41 current extension
records now match native SHA1(UTF-16LE), including default empty. Added
`probe_name_policy_sha1.py` and machine evidence; updated related docs. Full harness
23/23 PASS.


## 2026-12-05 — Extension SHA-1 case behavior measured

Mixed-case native tests prove `BMP`/`Bmp`, `ExE`/`EXE`, and `TXT` hash as their
lowercase records. `é` and `€` match exact UTF-16LE input. The helper folds ASCII
case before SHA-1. Expanded the native probe to 48/48 total checks and updated the
related docs. Full harness 23/23 PASS.


## 2026-12-05 — Protected callback NameInfo dataflow

Proved protected callback arg0 is the original NameInfo pointer, so its tested
`word(arg0+2)&8` predicate is `NameInfo.NamesParsed&8`. Arg1 is normalized access,
arg2 record+0x20; arg3 remains untyped. Expanded record verification to 61/61,
regenerated the callback dossier after 56/56 execution cases, and updated related
docs. Full harness 23/23 PASS.
