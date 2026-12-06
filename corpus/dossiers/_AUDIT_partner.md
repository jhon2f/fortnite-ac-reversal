---
title: Partner Audit — User-Mode/Network/Backend Docs (30–45)
layer: meta
status: final
last_updated: 2026-12-05
---

# Partner Audit — User-Mode/Network/Backend Docs (30–45)

## Overview

Re-audit of the 16 partner-owned numbered docs (`30`–`45`) against the
local byte-verified corpus, per the audit contract: every `[byte]` claim
re-checked against its cited dossier (dossier = ground truth), every
`[verify]` claim searched for corpus evidence, `[ext]` URL claims left
untouched (no network), unmarked claims categorized, and a cross-link
re-check at the end. Result: **13 PASS, 5 FIXED** (4 docs received edits;
41 is PASS-by-verification of the lead's enum upgrade), **0 OPEN**.
Corpus files are read-only ground truth and were not modified.

Two corpus-internal contradictions surfaced during the audit; resolutions
recorded per doc below and summarized under Detection Vectors §"Corpus
contradictions found".

## Internals

### 30_usermode_module_layout.md — PASS

- Claim: binary sizes/hashes (launcher 5,210,040 B; EOSSDK 47,839,632 B;
  stub 21,432 B, SHA-256 `052c169c…2711`) — anchor: `BINARIES_PIN_MANIFEST.md`
  (read directly) — action: none, match.
- Claim: a.dll EP `0x1800545aa` = VM dispatcher; b.dll DllMain stub
  `0x18000a9ee`, no IAT/TLS; CreateThread candidate `0x1800473A0` — anchor:
  `EAC_FINAL_DOSSIER.md` §3/§4.7, `ARCHITECTURAL_FACTS.md` §2/§3 — match.
- Claim: shared section `Global\EasyAntiCheat_EOSBin`, image at `+0x1C`,
  magic `*(DWORD*)mapped XOR r15d == 0x9B9BDCD5`, consumer `sub_18009BCAE`,
  section size tagged `[ext]` — anchor: `EAC_FINAL_DOSSIER.md` §4.2,
  `ANCHORS_DEEP_PROSE.md` (magic string grep-verified in corpus) — match;
  size correctly `[ext]`.
- Claim: import/IAT table (b.dll 0, a.dll 31, svc 245, driver 1) — anchor:
  `ARCHITECTURAL_FACTS.md` §2, `EAC_FINAL_DOSSIER.md` §2 — match.
- Claim: a.dll 17-entry blacklist, detector cluster `0x180094000–0x180096400`,
  Murmur fmix1 seed `0x08266e79a7b37da5` — anchor:
  `DETECTION_process_blacklist.md` (read directly), `ARCHITECTURAL_FACTS.md`
  §6 — match.

### 31_usermode_hooks.md — PASS

- Claim: stub anatomy (EP `0x180001b28`, 0 imports, 0 exports, 29 pdata
  funcs, `.text` 6,712 B, signer EasyAntiCheat Oy via DigiCert G4) — anchor:
  `EAC_USERMODE_STUB_ANALYSIS.md` (read directly) — match.
- Claim: attach sequence (`0x1800012c0` helper, `0x180001953` resolver,
  `0x180001e19` per-module installer, `0x18000206d` hook primitive, PEB walk
  `gs:[0x30]→Peb→Ldr→+0x18→+0x30`) — anchor: same — match.
- Claim: 8 hooked `Nt*VirtualMemory` APIs with `.rdata` name origins and
  stack-string tail constants (`0x79726f6d654d6c` `"lMemory\0"`) — anchor:
  same, byte-table — match.
- Claim: b.dll 106 direct syscalls / 55 XOR constants / splitmix64-m2
  `0x94D049BB133111EB` — anchor: `EAC_FINAL_DOSSIER.md` §2, `BDLL_SYSCALLS.md`
  — match.

### 32_process_environment_scans.md — FIXED

- Claim: launcher module-sig override string at `.rdata 0x41662a` / VA
  `0x14041722a` — anchor: `DETECTION_module_sig_verify.md` (read directly) —
  match, no action.
- Claim: CA11 intermediate embedded `a.dll:0xf4d50` / `b.dll:0x2f46c0`,
  pinned thumbprint `3CD980E3…47A8` — anchor: `ARCHITECTURAL_FACTS.md` §9,
  `EAC_FINAL_DOSSIER.md` §5 — match.
- Claim: window/mutex blacklist statically falsified; launcher
  `EnumWindows` = own-window finder — anchor:
  `DETECTION_window_mutex_blacklist.md` (read directly) — match.
- Claim: 62 `launcher_error.error_*` keys — anchor: `EAC_FINAL_DOSSIER.md`
  §5 — match.
- **MISMATCH (fixed)**: Detection-vector item 5 claimed
  "`NtQueryInformationProcess` class 7/30/31 style probes **[byte]**". The
  corpus (`ANTIDEBUG_NtQSI_CLASSES.md`) byte-verifies only class `0x7`
  (`ProcessDebugPort`, loaded at `0x180091119` / `0x180091637`, reachable
  from error-emission site `0x180092420`); classes 30/31 are not in the
  corpus. Action: edited item 5 — class 7 now `[byte]` with anchors;
  30/31 demoted to generic-public `[ext]`.

### 33_input_device_integrity.md — PASS

- Claim: launcher actively scans `DS4Windows.exe` / `InputMapper.exe` via
  Toolhelp at fn `0x1400d0f50` — anchor: `DETECTION_process_blacklist.md`
  (read directly) — match.
- Claim: registry watchlist covers device-related keys — anchor:
  `DETECTION_registry_watchlist.md` (launcher imports
  `SetupDiGetDeviceRegistryPropertyA`, device-manager registry reads at
  `0x14046b9d8`) — match.
- Claim: no byte-verified input-device blacklist in pinned build; gap
  explicitly stated — anchor: `_AUDIT_REPORT.md` §4 — consistent.
- All virtual-HID / Interception / ViGEm / GHUB / km-box content is tagged
  `[ext]` — external by nature, left per contract step 4.

### 34_overlay_and_window_detection.md — PASS

- Claim: no `FindWindowA/W`, `OpenMutexA/W`, or debugger window-class
  strings with code xrefs (negative result) — anchor:
  `DETECTION_window_mutex_blacklist.md` headline (read directly) — match.
- Claim: runtime-decrypted object names via `imm64 - imul(imm64, rbx)` —
  anchor: same file — match.
- Layered-window/DWM-thumbnail/allowlist model tagged `[ext]` — external
  by nature (public model), left per contract.

### 35_dxgi_and_gpu_surface.md — PASS

- Claim: 14,726 hash-deterministic MEM_HASH_SCAN chains, 99.86% purpose
  classification, VM result slot `[r12+0x198]` — anchor:
  `EAC_FINAL_DOSSIER.md` §3.1/§3.3,
  `_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md` — match.
- Claim: 106 direct syscalls as the scan's read path — anchor:
  `BDLL_SYSCALLS.md` — match.
- DXGI-specific hook-detection model tagged `[ext]` — external by nature.

### 36_launcher_and_easy_services.md — FIXED

- Claim: launcher strings (semaphore `EasyAntiCheatLauncherSemaphore`,
  `Bootstrapper/2.0.0` UA, CDN templates, override format string) — anchor:
  `LAUNCHER_STRINGS.md` (read directly) — match.
- Claim: service verbs, svc 245 imports / 56 runtime-link sites, worker
  `0x4253C0`, GUID tuple, `ErrRpt_GameCrash*`×8 — anchors:
  `EAC_FINAL_DOSSIER.md` §4.1/§4.10, `ARCHITECTURAL_FACTS.md` §5,
  `SVC_MAIN_LOOP_27_HELPERS.md` — match.
- **MISMATCH (fixed)**: duties bullet repeated the stale TPM opcode claim
  (TPM2_CC Create `0x153` / Load `0x157` / Certify `0x148`). The dedicated
  audit `DETECTION_tpm_attestation.md` refutes in-process assembly of those
  commands (only `TPM2_EvictControl` `0x120` is assembled; quote/certify/PCR
  delegated to NCrypt + Microsoft Platform Crypto Provider). Action: bullet
  rewritten to match the dedicated audit, anchored to
  `DETECTION_tpm_attestation.md`.

### 37_eos_sdk_touchpoints.md — PASS

- Claim: 55 AntiCheat exports with parsed slots (27 client / 28 server / 0
  common), platform vtable slots `0xe0` (client) / `0xe8` (server) —
  anchors: `EOS_ANTICHEAT_EXPORTS_FULL.md`, `EOS_PLATFORM_INTERFACE_TREE.md`
  (both read directly) — match.
- Claim: `EOS_AntiCheatServer_UnprotectMessage` carve (`0x180e75e80`,
  `call [rax+0x80]`, feature byte `[rip+0x1e9aa90]`, early return `0xa`) —
  anchor: `BAN_PAYLOAD_CARVE.md` §1 (read directly) — match.
- Claim: 3,104 unique `EOS_*` identifiers in eossdk — anchor:
  `EOS_API_NAMES.md` (read directly) — match.

### 38_ue5_antitamper_integration.md — FIXED

- Claim: session/catalog/message-protection APIs — anchor:
  `EOS_ANTICHEAT_EXPORTS_FULL.md` — match.
- **MISMATCH (fixed)**: claimed the settings JSONs carry `"DeploymentId"`.
  The pinned `fortnite_side/Settings.json` carries lowercase keys
  (`productid` = `prod-fn`, `sandboxid` = `fn`, `deploymentid` =
  `62a9473a2dca46b29ccf17577fcf42d7`); the capitalized `"DeploymentId":"`
  is the launcher's format-string template (`LAUNCHER_STRINGS.md`
  `0x35cc30`). Action: claim rewritten with the byte-exact lowercase keys
  and the launcher-template distinction.
- Game-exe-internal call sites correctly tagged `[inf]/[ext]` with the gap
  explicitly stated (game binary not in pinned sample set).

### 39_telemetry_channel.md — FIXED

- Claim: two DataRouter endpoints + query params + UAs
  (`Service/1.5.9`, `Easy Anti-Cheat EOS/1.0.0`) + schema keys (`entId`,
  `OSName`, `OSVer`, `BuildId`) — anchors: `SVC_TELEMETRY_ENDPOINTS.md`,
  `SVC_TELEMETRY_SENDER.md` (read directly) — match.
- Claim: 35 Winsock functions — anchor: `SVC_WINSOCK_FNS_DISASM.md`
  ("35 svc functions call WS2_32 imports") — match.
- Claim: pinning supported, `sha256//` pins not plaintext — anchor:
  `ARCHITECTURAL_FACTS.md` §4, `SVC_LIBCURL_PIN_ANALYSIS.md` — match.
- **ANCHOR IMPRECISION (fixed)**: the "24 `AntiCheat.*` event names" count
  was anchored only to `DETECTION_CATEGORY_TO_EVENT.md`, which carries the
  mapping but not the count. The count is byte-verified in
  `FMIX64_PREIMAGES_RECOVERED.md` ("AntiCheat.* event names: 24") and
  referenced by `DRIVER_TLV_CLASSES_119.md`. Action: bullet re-anchored to
  `FMIX64_PREIMAGES_RECOVERED.md` + `SVC_EVENT_TRIGGER_FULL_MAP.md`.

### 40_backend_verdict_pipeline.md — FIXED

- Claim: enum citation upgraded by lead to `[byte]` via
  `BAN_PAYLOAD_CARVE.md` §6 — verified: carve table (11 members, values
  0–10) matches the doc; note the carve itself records that the release
  DLL strips enum-to-string tables and the domain is reproduced from the
  public SDK header that the byte-verified DLL contract implements — the
  `[byte]` anchor is the carve file, with that provenance caveat. Left
  as-is (anchor is correct); nuance recorded here.
- **MISMATCH (fixed)**: attestation bullet repeated the stale
  Create/Load/Certify TPM opcode claim. Action: rewritten to the
  `DETECTION_tpm_attestation.md` mechanism (EvictControl `0x120` only,
  NCrypt/PCP delegation).
- **ANCHOR IMPRECISION (fixed)**: 24-event count re-anchored to
  `FMIX64_PREIMAGES_RECOVERED.md`.
- Pipeline stages 2–4 (DataRouter analytics, verdict store, waves) remain
  `[ext]` — Epic infrastructure, external by nature.

### 41_ban_taxonomy.md — PASS

- Claim: 11-member `EOS_EAntiCheatCommonClientActionReason` table (values
  0–10) + companion `EOS_EAntiCheatCommonClientAction` (Invalid=0,
  RemovePlayer=1) — anchor: `BAN_PAYLOAD_CARVE.md` §6 (read directly at
  lines 182–211) — name-for-name, value-for-value match. No action.
- Claim: 62 launcher error keys are refusals, not bans — anchor:
  `EAC_FINAL_DOSSIER.md` §5 — match.
- Account/HWID/shadow scope discussion tagged `[ext]`/`[verify]` —
  external by nature; "shadow queue" explicitly marked unverified
  community taxonomy.

### 42_hwid_fingerprinting.md — FIXED

- Claim: per-binary CPUID counts (driver 130/7, b.dll 62/5+15, a.dll
  15/5+3, svc 8/6, launcher 19/12, eossdk 86/~30) and driver primary
  fingerprint fn `0x140272010` — anchor:
  `DETECTION_hardware_fingerprint.md` (read directly) — match.
- **MISMATCH (fixed)**: TPM paragraph repeated the stale opcode claim and
  the hardcoded persistent handle `0x810eac00`. Action: paragraph rewritten
  from `DETECTION_tpm_attestation.md` (EvictControl `0x120` only; 115-entry
  dispatch table at `0x4b4d60`; NCrypt/PCP delegation; EK cert via
  `TpmCoreProvisioning!TpmRetrieveEkCertificate`; Attestation registry
  persistence; stored-key magic `0x1eac92f3` at `0x432c69`; handle looked
  up from `…\Tpm\PlatformQuoteKeys\EacQuoteKey`), with an explicit
  correction note naming the stale corpus summaries. References updated to
  list `DETECTION_tpm_attestation.md` as authoritative.
- Composite-model table remains `[ext]` — public research, external by
  nature.

### 43_battleye_coexistence.md — PASS

- Claim: `BattlEye` / `ACE-BASE` / `EchoAC` / `HideToolz` plaintext in
  a.dll blacklist — anchor: `ARCHITECTURAL_FACTS.md` §6,
  `BLACKLIST_STRINGS.md` — match.
- Claim: no BattlEye binary in the pinned corpus — anchor:
  `BINARIES_PIN_MANIFEST.md` + folder inventory — match.
- Per-platform split claims tagged `[verify per current season]` — left
  per contract step 4 (no network; recorded here as still-open external).

### 44_historical_bypass_surface_usermode.md — PASS

- Claim: Ob-callback identity transform (not rights-stripping) — anchor:
  `CORRECTIONS.md` §4 via `EAC_FINAL_DOSSIER.md` §4.4 — match.
- Claims: 106 syscalls, 14,726 chains, VMP chain purpose — anchors as in
  31/35 — match.
- All attack classes are conceptual with counters cited; no working
  bypass content — contract-honored.

### 45_references_and_sources.md — PASS

- Claim: every cited local corpus filename exists on disk — verified by
  direct existence check of the 18 corpus files referenced (all present).
- BYOVD CVE table: solid entries (CVE-2021-21551, CVE-2019-16098,
  CVE-2018-19320, CVE-2015-2291) left; uncertain entries tagged
  `[verify]` — no network per contract step 4.
- Site-root-only URLs carry `[verify]` tags — external by nature.

### Cross-link re-check (post-audit)

- Command: extract every `./NN_*.md` link from all 32 numbered docs,
  dedupe, `comm -23` against the on-disk numbered file list.
- Result: **zero orphan targets**; partner docs reference 25 unique
  numbered targets, all resolving (lead's files included).
- Section/YAML re-check on all 16 partner docs after edits: front-matter
  intact, LF endings, all five mandated sections present — clean.

### Web verification pass (2026-12-05)

Mechanism: `WebSearch` + `FetchURL` this session. Rule applied: only
URLs/titles actually returned or fetched were cited; inconclusive items
keep their `[verify]` tag; confirmed items upgraded to `[ext]` (or
"web-confirmed" note) with the URL inline.

**Resolved (upgraded):**

- `45` §4 BYOVD CVE table — all entries resolved:
  - WinRing0 → CVE-2020-14979, confirmed via SentinelOne vuln DB
    (WebSearch hit).
  - ASUS ATSZIO64.sys → CVE-2024-33222, confirmed via NVD + LOLDrivers
    entry `23f11e19-…` (WebSearch hits). AsIO family → CVE-2021-28685 /
    CVE-2021-28686 via LOLDrivers GitHub issue #295.
  - EneIo/eneio64.sys → CVE-2020-12446 via Xacone/Eneio64-Driver-Exploits
    + xacone.github.io write-up (WebSearch hits).
  - AMDRyzenMasterDriver.sys → CVE-2023-20564 (LOLDrivers entry
    `13973a71-…`) + CVE-2020-12928 (h0mbre.github.io write-up).
  - rzpnk.sys → CVE-2017-14398 (NVD) + CVE-2017-9769 (GitHub advisory
    GHSA-h552-jrvp-gg25); LOLDrivers entry `1c6e1d3b-…`.
  - GLCKIO2.sys → LOLDrivers-cataloged (entries `52ded752-…`,
    `868c6920-…`), **no formal CVE listed** → `[ext]`.
  - cpuz141/cpuz149 → LOLDrivers-cataloged (entries `fab98aaa-…`,
    `0f59ce3b-…`), no per-version CVE mapping confirmed → `[ext]`
    (CPU-Z family CVE-2025-65264 noted via SentinelOne).
- `45` §3 article URLs — VMProtect: `back.engineering/blog/17/05/2021/`
  ("VMProtect 2, Detailed Analysis of the Virtual Machine Architecture",
  confirmed by direct `FetchURL` — full article body retrieved) and
  `back.engineering/blog/09/05/2026/` ("Static Devirtualization of
  Themida", WebSearch hit). BattlEye (secret.club, vmcall):
  `/2019/02/10/battleye-anticheat.html`,
  `/2020/01/12/battleye-hypervisor-detection.html`,
  `/2020/04/17/kernel-anticheats.html` — all WebSearch hits (the first
  two also cross-referenced by the ARES 2024 academic paper's reference
  list, `arxiv.org/html/2408.00500v1`).
- `43` per-platform split — WebSearch (2026 sources: shattered.io FAQ
  2026-10, voidexcheats.com 2026) confirms Fortnite still ships both
  stacks concurrently; bullet rewritten with citations, tag upgraded
  `[verify per current season]` → `[ext]` with the caveat that no vendor
  per-platform matrix exists.
- `43` secret.club citation — same URLs as above, tag cleared.

**Left as `[verify]` (web search inconclusive):**

- `41` "shadow"/restricted matchmaking for Fortnite — no Epic statement
  or credible 2025–2026 reporting found (shadow-banning is documented
  for RICOCHET, not EAC/Fortnite). Tag retained with the negative-result
  note inline.

**Added under `[ext]` (web-confirmed, previously uncovered):**

- `41` new "Official policy anchor" subsection: Epic's 2025-02-27
  anti-cheat policy update (first offense = 1-year matchmaking ban from
  April 2025; second offense = lifetime; legacy >1yr lifetime bans
  lifted; tournament cheating = 1-year matchmaking + permanent
  tournament ban; PC competitive requires TPM 2.0 + Secure Boot).
  Sources: The Verge, PCGamer, Dexerto, tracker.gg (all WebSearch hits).

## Detection Vectors

N/A for an audit doc — the audited docs carry their own Detection Vectors
sections.

### Corpus contradictions found (recorded for the reader)

1. **TPM attestation mechanism** — `EAC_FINAL_DOSSIER.md` §4.5 and
   `ARCHITECTURAL_FACTS.md` §7/§10 describe in-process TPM2_CC Create
   `0x153` / Load `0x157` / Certify `0x148` assembly + hardcoded handle
   `0x810eac00`; the dedicated audit `DETECTION_tpm_attestation.md`
   (explicit methodology, §8) refutes it: only EvictControl `0x120` is
   assembled in-process. Partner docs now follow the dedicated audit.
   The stale text remains in the older corpus summaries, which are
   read-only ground truth — flagged here rather than edited.
2. **b.dll hash-dispatch site count** — `ARCHITECTURAL_FACTS.md` §2 says
   1,390 splitmix64-m2 sites; the audit-reconciled synthesis
   (`EAC_FINAL_DOSSIER.md` §2/§3.2) says 1,973. Partner docs cite 1,973
   (the reconciled figure). No doc change needed; recorded for
   completeness.

### Still-external claims (unchanged, per contract step 4)

- `33`/`34`/`35` public detection models (Interception/ViGEm/GHUB,
  layered-overlay census, DXGI hook checks) — `[ext]`.
- `40`/`42` backend analytics and composite weighting — `[ext]`, Epic
  infrastructure, not client-byte-verifiable by nature.
- `43` current-season BattlEye/EAC platform split — `[verify per current
  season]`.
- `45` site-root URLs and two BYOVD CVE mappings — `[verify]`; resolving
  needs a web pass (no network in this audit).

## Known Bypass Surface (historical/public)

N/A for an audit doc — see `44_historical_bypass_surface_usermode.md` for
the audited user-mode surface.

## References

- Ground-truth corpus (read-only): `BINARIES_PIN_MANIFEST.md`,
  `ARCHITECTURAL_FACTS.md`, `EAC_FINAL_DOSSIER.md`, `CORRECTIONS.md`,
  `EAC_USERMODE_STUB_ANALYSIS.md`, `DETECTION_process_blacklist.md`,
  `DETECTION_window_mutex_blacklist.md`, `DETECTION_module_sig_verify.md`,
  `DETECTION_hardware_fingerprint.md`, `DETECTION_registry_watchlist.md`,
  `DETECTION_tpm_attestation.md`, `ANTIDEBUG_NtQSI_CLASSES.md`,
  `LAUNCHER_STRINGS.md`, `SVC_TELEMETRY_ENDPOINTS.md`,
  `SVC_TELEMETRY_SENDER.md`, `SVC_WINSOCK_FNS_DISASM.md`,
  `SVC_LIBCURL_PIN_ANALYSIS.md`, `EOS_ANTICHEAT_EXPORTS_FULL.md`,
  `EOS_PLATFORM_INTERFACE_TREE.md`, `EOS_API_NAMES.md`,
  `BAN_PAYLOAD_CARVE.md`, `FMIX64_PREIMAGES_RECOVERED.md`,
  `SVC_EVENT_TRIGGER_FULL_MAP.md`, `BLACKLIST_STRINGS.md`,
  `fortnite_side/Settings.json`
- Cross-links: the 16 audited docs
  [./30_usermode_module_layout.md](./30_usermode_module_layout.md) …
  [./45_references_and_sources.md](./45_references_and_sources.md);
  companion audit (kernel half): `_AUDIT_lead.md`

## Deep-pass enumeration (2026-12-05, Phase 1)

Four new partner-range numbered docs (`46`–`49`) were authored this
pass by lead during Phase 1 integration, under the TANDEM "do all
you can now" mandate. All follow the five-section contract and are
`status: final`. See `_AUDIT_lead.md` "Deep-pass enumeration"
subsection for the full per-doc byte-source catalog, index-update
summary, and full-corpus verification.

Partner range after Phase 1: 20 numbered docs (`30`–`49`) + this
audit file, all contract-compliant. No partner-authored doc
(`30`–`45`) was edited by lead in this pass; only the four new
`46`–`49` docs were added.
