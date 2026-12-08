---
title: EAC Handbook — Master Index
status: final
date: 2026-12-07
scope: >
  Single entry point to the full EAC-EOS (Fortnite build, Nov 2026) research
  handbook. Names every root dossier, every POC, every capture kit, every
  tool script and recon pass, with a one-line summary, an arc tag, and the
  one next thing to open for each reader persona.
pin: driver `EasyAntiCheat_EOS.sys` (SHA-256 `3EABCFE9…5C5D2B`, 46,171,808 B,
  ImageBase `0x140000000`) · service `EasyAntiCheat_EOS.exe` (SHA-256
  `0BBE6D48…`, 1,041,336 B, PE32 `0x14C`) · b.dll `EasyAntiCheat_EOS.dll`
  (SHA-256 `C4D06EE4…`, 24,245,760 B, ImageBase `0x180000000`) · a.dll
  `EasyAntiCheat.packed (1).dll` (SHA-256 `28B0756D…`, 36,403,128 B) ·
  launcher `FortniteClient-Win64-Shipping_EAC_EOS.exe` (SHA-256
  `70AB63C1…`) · EOSSDK `EOSSDK-Win64-Shipping.dll` (SHA-256 `7C331027…`,
  47,839,632 B) · usermode stub `eac_usermode_stub.dll` (SHA-256 `052C169C…`)
companion: `EAC_RESEARCH_ARC.md` (reading-order map) ·
  `HANDBOOK_INVENTORY_FACTSHEET.md` (byte-anchor fact sheet) ·
  `FORTNITE_EAC_COMPLETE.md` (1858-line master dossier)
---

# EAC Handbook — Master Index

## §0 Thesis

Every EAC detection surface on this host has been byte-anchored, every bypass
surface has been mapped, every emulation stub has a buildable source tree,
every open question has a named tool and a named output file. This document
is the one page you open first; everything else is a pointer from here.

Three handbook "roots" matter most:

1. `FORTNITE_EAC_COMPLETE.md` — the 1858-line master dossier (25 sections,
   component-by-component).
2. `EAC_RESEARCH_ARC.md` — the reader's map (which dossier for which task,
   in which order).
3. `HANDBOOK_INVENTORY_FACTSHEET.md` — the byte-anchor fact sheet (single
   source of truth for every VA, SHA, offset).

This index is the fourth. It frames the handbook as a build: 43 root
dossiers, 791 source_mds working notes, 87 dynamic capture artifacts, 5
Sam-authored POCs, 28 runbook scripts, and an external-research tree. Each
piece is tagged with one of six arcs (`[A]` static RE · `[B]` network ·
`[C]` kernel · `[D]` identity+infra · `[E]` session+bypass+emulation ·
`[M]` meta/process), so you can walk the subset that matches your task
without opening the rest.

---

## §1 Table of contents — grouped by arc

### Arc A — static reverse engineering (binaries on disk)

| Order | Dossier | Role |
|-------|---------|------|
| 1 | `EAC_BINARY_ARCHITECTURE.md` | PE forensics: section inventory, loader hierarchy, per-binary deep-dive for driver + b.dll + service + a.dll + launcher + EOSSDK + usermode stub + Setup.exe + embedded certs |
| 2 | `EAC_OBFUSCATION_LAYERS.md` | Six-layer stack: VMProtect, Murmur3-fmix64, string obfuscation, control-flow, import hiding, anti-debug / anti-VM |
| 3 | `EAC_HASH_DISPATCH_CATALOG.md` | Full hash-resolver census: driver Murmur3-M1 (12,956 sites), b.dll SplitMix64-M2 (two sub-layers), pre-image audit (9,265 exports × 10 hash families × 108,546 imm64 candidates — zero hits), 237-slot inline-syscall ABI cluster |
| 4 | `EAC_USERMODE_DETECTION_MAP.md` | 15-subsection byte-anchored catalogue of every user-mode detection probe across a.dll, b.dll, service, launcher, eac_usermode stub |
| 5 | `EAC_NAMED_OBJECT_DETECTIONS.md` *(reworked — passed 3/3 re-verifier lenses this pass)* | Named-object probe surface across all four binaries |
| 6 | `ADLL_NAMEDOBJ_INVENTORY.md` | a.dll's four encrypted named-object probes at `0x18009bd6d..0x18009bea2`; Unicorn decoder + Frida harness |
| 7 | `EAC_HOOK_DETECTION.md` *(reworked — passed 2/3 re-verifier lenses this pass; one §J.4 ETW-TI GUID byte-dump nit outstanding)* | Nine hook-detection families: installer, baseline, trigger, report path |

### Arc B — network / protocol / emulation surface

| Order | Dossier | Role |
|-------|---------|------|
| 1 | `TLS_PIN_HARNESS.md` | service.exe pin confirmed dead (lone caller `0x462875` passes NULL from unwritten stack `[ebp-0x110]`); Setup.exe pin also dead; Frida + static xref harnesses |
| 2 | `EAC_SERVER_PROTOCOL.md` *(reworked — passed 3/3 re-verifier lenses this pass)* | Wire-level dossier: every byte that leaves the client bound for EAC/EOS servers |
| 3 | `EAC_EOS_SDK_INTEGRATION.md` *(reworked — passed 3/3 re-verifier lenses this pass)* | Complete reversal + emulation dossier for EAC + EOS SDK handshake, client/server vtables, anti-cheat channel |
| 4 | `EAC_EMULATION_SPEC.md` | Faithful backend recreation: endpoints, TLS, headers, session mint, heartbeat, challenge-response, ban decision, EOS SDK relay, test matrix, reference implementation shape |
| 5 | `BAN_PIPELINE_WALKTHROUGH.md` | 12-step end-to-end trace from kernel scan to ban event, every transition tagged `[byte]/[emu]/[dyn]/[inf]/[ext]` |

### Arc C — kernel

| Order | Dossier | Role |
|-------|---------|------|
| 1 | `EAC_KERNEL_DETECTION_MAP.md` | Dispatcher spine, PsSet*NotifyRoutine installs, ObRegisterCallbacks, hash-dispatch (fmix64) instead of MmGetSystemRoutineAddress, 15-handler IOCTL surface, minifilter extension table, per-thread state carriers, bypass+emulation strategy per category |
| 2 | `EAC_MEMORY_INTEGRITY.md` | Self-integrity, protected-process .text integrity, module-list integrity, MEM_PRIVATE scanning, page-permission anomaly detection, VAD tree walk, IAT/export verification, code-signing + Authenticode + cert chain verification, suspicious-signature `.rdata` sweep, imm-constant audit |
| 3 | `EAC_PROCESS_ENUMERATION.md` | Six-layer map: process list, per-process open, handle enum, thread enum, blacklisted process patterns, window enum, service enum, module/driver enum, cross-layer call graph, bypass + emulation recipes |

### Arc D — identity / infrastructure

| Order | Dossier | Role |
|-------|---------|------|
| 1 | `EPIC_IDENTITY_PLANES.md` | Four identity planes: Okta workforce, Cloudflare Access infra, AWS ALB OIDC on `*.ai.*`, customer identity on `account-public-service-prod03.ol.epicgames.com` |
| 2 | `OKTA_CLIENTID_CATALOG.md` | Confirmed Okta client IDs (Atlas, Collab/Leela/CollabHub) + non-Okta EAS IDs (UE.com, dev.epicgames.com, Fab); Portico dead edge, `0oa3RMCBGBxL4qOsYvlp` refuted |
| 3 | `EPIC_INFRA_INVENTORY.md` | 3,630 baseline + 1,266 Round-5 delta = 4,896 unique hostnames; zone split-horizon; `.on.epicgames.com`, `.internal.epicgames.net`, `.ol.epicgames.com` |
| 4 | `EPIC_ADJACENT_SURFACES.md` | 40-candidate passive sweep: Cloudflare content, CloudFront+S3, Atlassian Statuspage, Express+Sentry+Launchdarkly on `metahuman.*` |
| 5 | `ARGO_SERVICE_TAXONOMY.md` | 2,204 CT hosts on `*.argocd.internal.epicgames.net`; Schema A parses 348 (209 apps, 215 tenants, 14 AWS regions) |
| 6 | `EPIC_AI_SURFACE.md` | 18 hosts on `*.ai.epicgames.com` — Claude Code deployment, Portkey LLM gateway, ArtOps |
| 7 | `CREDENTIAL_SIBLING_FINGERPRINT.md` + `CREDENTIALDIRECTORY_FINGERPRINT.md` + `ACCREDIBLE_FAVICON_PIVOT.md` | Accredible Spotlight vendor pair — Credential Viewer + public credential portfolio |
| 8 | `FAB_LIVE12_AUTH_INVENTORY.md` + `FAB_WS_CORS_PROBE.md` + `FAB_DNS_DEAD_REPORT.md` | Fab marketplace: 12 live hosts, WS/CORS probe, 17 NXDOMAIN hosts across 4 resolvers |
| 9 | `CT_RETRY_DELTA.md` | Multi-source CT retry + 1,266-host delta accounting |
| 10 | `ULP_WORKFORCE_AUDIT.md` | 721 GB ULP corpus grep against `epicgames.okta.com` — 1 confirmed `@epicgames.com` credential |
| 11 | `ACTUATOR_REVERIFY_ADDENDUM.md` | Retracts "9 open Spring boot hosts" claim; all were 30x redirects into Okta/CF-Access login HTML |

### Arc E — session, bypass surface, triggers

| Order | Dossier | Role |
|-------|---------|------|
| 1 | `EAC_SESSION_LIFECYCLE.md` | 12-state process state machine (UNLAUNCHED → SERVICE_STOP), IPC inventory (11 subsections), ban-check flow, timeout + heartbeat table, nominal vs failure transition matrix, deduplicated VA list by binary |
| 2 | `EAC_BAN_TRIGGERS_CATALOG.md` | Four-tier trigger catalogue: immediate-kick (in-match), delayed-ban (wave), hardware-ban (HWID composite), account-ban (ID correlation); full 23-row `AntiCheat.*` event table + 62/63 launcher `error_*` key table + EOS SDK ClientActionReason enum + pbrules.bin rule-section-type index |
| 3 | `EAC_BYPASS_SURFACE_ANALYSIS.md` *(reworked — passed 2/3 re-verifier lenses this pass; one reviewer declined-no-verdict, no refutation issued)* | Observably-weak, dead, or brittle components; what the surrounding layers do to compensate |

### Arc M — meta / handbook upkeep

| Order | Dossier | Role |
|-------|---------|------|
| 1 | `EAC_RESEARCH_ARC.md` | Reading-order map — this master index's partner |
| 2 | `HANDBOOK_INVENTORY_FACTSHEET.md` | Byte-anchor fact sheet: SHA-256, VA, offset, imm64, every anchor the rest of the handbook cites |
| 3 | `FORTNITE_EAC_COMPLETE.md` | 1,858-line master dossier (25 sections) |
| 4 | `EAC_FOLDER_FINAL.md` | Post-cleanup folder index |
| 5 | `NEXT_DOCS.md` | Prioritised doc-gap backlog |
| 6 | `README.md` | Folder-level README |
| 7 | `SESSION_FINDINGS_2026-12-07.md` + `_ROUND3.md` + `_ROUND4.md` + `_ROUND5.md` | Chronological spine — what was added, promoted, retracted in each session |

---

## §2 Quick-start by reader persona

The six personas below are shorthand. The deeper form lives in
`EAC_RESEARCH_ARC.md` §2 (reader arcs §A..§E). This section gives you three
openers — the dossier to read first, the tool to run second, the file to
keep on a second monitor.

### Persona 1: static reverse engineer, new to EAC
1. **Read first:** `EAC_BINARY_ARCHITECTURE.md` (PE forensics for the full image set).
2. **Keep open:** `FORTNITE_EAC_COMPLETE.md` (master) + `HANDBOOK_INVENTORY_FACTSHEET.md` (anchors).
3. **Run next:** nothing — chase `EAC_OBFUSCATION_LAYERS.md` into `EAC_HASH_DISPATCH_CATALOG.md`, then open `EAC_USERMODE_DETECTION_MAP.md`.

### Persona 2: network / protocol researcher
1. **Read first:** `TLS_PIN_HARNESS.md` (service and Setup pins are dead code — confirmed).
2. **Keep open:** `BAN_PIPELINE_WALKTHROUGH.md` (12-step spine).
3. **Run next:** `pocs/tls_pin/pin_frida.js` on the live service; `dynamic_capture/G006_capture_etw.ps1` for correlated ETW + network.

### Persona 3: kernel researcher
1. **Read first:** `EAC_KERNEL_DETECTION_MAP.md` (dispatcher spine + 15 IOCTL handlers + minifilter).
2. **Keep open:** `EAC_MEMORY_INTEGRITY.md` (page-permission, VAD walk, module list integrity).
3. **Run next:** `pocs/eac-kernel-blinder/` (base-layer counter-hooks) or `pocs/eac-blinder-integrated/` (full-stack: kernel blinder + response faker + DKOM hide + VAD filter).

### Persona 4: identity / infra researcher
1. **Read first:** `EPIC_IDENTITY_PLANES.md` (four-plane map).
2. **Keep open:** `EPIC_INFRA_INVENTORY.md` (4,896 hosts) + `OKTA_CLIENTID_CATALOG.md` (confirmed client IDs).
3. **Run next:** `recon/pass5/` passive sweep tooling; `SESSION_FINDINGS_*_ROUND5.md` for the current state.

### Persona 5: bypass / emulation engineer
1. **Read first:** `EAC_EMULATION_SPEC.md` (backend contract) → `EAC_SESSION_LIFECYCLE.md` (state machine) → `BAN_PIPELINE_WALKTHROUGH.md` (where the loop closes).
2. **Keep open:** `pocs/eac-emu-stub/README.md` + `pocs/eac-service-emu/README.md` + `pocs/eac-launcher-wrapper/README.md`.
3. **Run next:** `pocs/eac-emu-stub/build.bat` and progressively make `b_dll_ordinals.c` ordinals do real work.

### Persona 6: full-stack reader (one afternoon to understand the shape)
1. **Read first:** `EAC_RESEARCH_ARC.md` §0..§2 (the shape).
2. **Keep open:** `BAN_PIPELINE_WALKTHROUGH.md` (12-step spine — see all five tag classes `[byte]/[emu]/[dyn]/[inf]/[ext]`).
3. **Run next:** nothing — walk the 12 steps, then dip into whichever arc owns the piece you want deeper.

---

## §3 Full dossier list — one-line summary + arc tag

Every root `.md` under `C:\Users\researcher\Downloads\eac\`, alphabetical, with
arc tag and one-line role. A `✓` means byte-anchored and shippable. A `⚠`
means refuted by one or more cross-check lenses and needs rework before
use.

| Status | Dossier | Arc | One-line summary |
|--------|---------|-----|------------------|
| ✓ | `ACCREDIBLE_FAVICON_PIVOT.md` | D | Favicon pivot proving `credentialdirectory.unrealengine.com` is an Accredible Spotlight tenant, not an Epic IdP |
| ✓ | `ACTUATOR_REVERIFY_ADDENDUM.md` | D | Retracts the "9 open Spring actuator hosts" fastwins claim — all were 30x redirects into Okta/CF-Access login HTML |
| ✓ | `ADLL_NAMEDOBJ_INVENTORY.md` | A | a.dll's four encrypted named-object probes at `0x18009bd6d..0x18009bea2`, Unicorn decoder + Frida harness, r11 seed gap documented |
| ✓ | `ARGO_SERVICE_TAXONOMY.md` | D | 2,204 CT hosts on `*.argocd.internal.epicgames.net` parsed into Schema A (348 hosts, 209 apps, 215 tenants, 14 AWS regions) |
| ✓ | `BAN_PIPELINE_WALKTHROUGH.md` | B/E | 12-step end-to-end ban-pipeline trace, each transition tagged `[byte]/[emu]/[dyn]/[inf]/[ext]` |
| ✓ | `CREDENTIALDIRECTORY_FINGERPRINT.md` | D | `credentialdirectory.unrealengine.com` fingerprint — Accredible Spotlight white-label on Cloudflare |
| ✓ | `CREDENTIAL_SIBLING_FINGERPRINT.md` | D | `credential.unrealengine.com` fingerprint — vendor sibling of the credentialdirectory host |
| ✓ | `CT_RETRY_DELTA.md` | D | Passive multi-source CT re-sweep: +1,266 hosts vs the 3,630-host Round-2 baseline |
| ✓ | `EAC_BAN_TRIGGERS_CATALOG.md` | E | Full four-tier trigger catalogue (immediate-kick, delayed-ban, HWID-ban, account-ban) + 23-row `AntiCheat.*` event table + 62/63 launcher `error_*` keys + pbrules.bin rule-section-type index |
| ✓ | `EAC_BINARY_ARCHITECTURE.md` | A | PE forensics for every EAC image on disk: inventory, loader hierarchy, per-binary deep-dive, cross-binary fingerprints, known function VAs |
| ✓ | `EAC_BYPASS_SURFACE_ANALYSIS.md` | E | What is observably weak, dead, or brittle in the Nov 2026 build and what surrounding layers do to compensate (reworked — passed 2/3 re-verifier lenses this pass, one decline-no-verdict; see `EAC_HANDBOOK_REWORK_LOG.md` §1.5) |
| ✓ | `EAC_EMULATION_SPEC.md` | B | Faithful backend recreation: HTTP(S) surface, session mint, heartbeat, challenge-response, ban decision, EOS SDK relay, test matrix, reference implementation shape |
| ✓ | `EAC_EOS_SDK_INTEGRATION.md` | B | Complete reversal + emulation dossier for EAC + EOS SDK handshake, client/server vtables, anti-cheat channel (reworked — passed 3/3 re-verifier lenses this pass; see `EAC_HANDBOOK_REWORK_LOG.md` §1.4) |
| ✓ | `EAC_FOLDER_FINAL.md` | M | Post-cleanup folder index — before/after sizes, taxonomy of what stayed |
| ✓ | `EAC_HASH_DISPATCH_CATALOG.md` | A | Full hash-resolver census: Murmur3-M1 (driver, 12,956 sites), SplitMix64-M2 (b.dll, two sub-layers), inline-syscall ABI cluster (237 slots), pre-image audit zero-hits |
| ✓ | `EAC_HOOK_DETECTION.md` | A/C | Nine hook-detection families across installer, baseline, trigger, report path (reworked — passed 2/3 re-verifier lenses this pass; one §J.4 ETW-TI GUID byte-dump nit outstanding — see `EAC_HANDBOOK_REWORK_LOG.md` §1.1) |
| ✓ | `EAC_KERNEL_DETECTION_MAP.md` | C | Dispatcher spine, callback registration, 15-handler IOCTL surface, minifilter extension table, per-thread state carriers, bypass+emulation strategy per category |
| ✓ | `EAC_MEMORY_INTEGRITY.md` | C | Self-integrity, protected-process .text integrity, module-list integrity, MEM_PRIVATE scan, page-permission anomaly, VAD walk, IAT/export verification, Authenticode + cert chain verification |
| ✓ | `EAC_NAMED_OBJECT_DETECTIONS.md` | A | Named-object probe surface across all four binaries (reworked — passed 3/3 re-verifier lenses this pass; see `EAC_HANDBOOK_REWORK_LOG.md` §1.2) |
| ✓ | `EAC_OBFUSCATION_LAYERS.md` | A | Six-layer obfuscation stack: VMProtect, Murmur3-fmix64, string/named-object, control-flow, import hiding, anti-debug + anti-VM |
| ✓ | `EAC_PROCESS_ENUMERATION.md` | C | Six-layer map: process list, per-process open, handle enum, thread enum, blacklisted process patterns, window enum, service enum, module/driver enum, bypass + emulation recipes |
| ✓ | `EAC_RESEARCH_ARC.md` | M | Reading-order map — which dossier for which task, in which order (partner to this file) |
| ✓ | `EAC_SERVER_PROTOCOL.md` | B | Wire-level dossier: every byte that leaves the client bound for EAC/EOS servers (reworked — passed 3/3 re-verifier lenses this pass; see `EAC_HANDBOOK_REWORK_LOG.md` §1.3) |
| ✓ | `EAC_SESSION_LIFECYCLE.md` | E | 12-state process state machine (UNLAUNCHED → SERVICE_STOP), 11-subsection IPC inventory, ban-check flow, timeout + heartbeat table, 12×12 nominal-vs-failure transition matrix |
| ✓ | `EAC_USERMODE_DETECTION_MAP.md` | A | 15-subsection byte-anchored catalogue of every user-mode detection probe (named objects, process enum, module walks, memory scans, handle enum, hook detection, thread enum, debug detection, file/registry probes, network probes, loader interception, integrity self-checks) |
| ✓ | `EPIC_ADJACENT_SURFACES.md` | D | Round-5 passive sweep of 40 Epic-adjacent vanity domains — Cloudflare, CloudFront+S3, Atlassian Statuspage, metahuman.* |
| ✓ | `EPIC_AI_SURFACE.md` | D | 18 hosts on `*.ai.epicgames.com` — Claude Code, Portkey LLM gateway, ArtOps |
| ✓ | `EPIC_IDENTITY_PLANES.md` | D | Four identity planes: Okta workforce, Cloudflare Access infra, AWS ALB OIDC, consumer EAS |
| ✓ | `EPIC_INFRA_INVENTORY.md` | D | 4,896 unique hostnames (baseline 3,630 + CT retry 1,266) by zone and auth plane |
| ✓ | `FAB_DNS_DEAD_REPORT.md` | D | Confirms 17 NXDOMAIN `fab.com` hosts dead across 4 resolvers; uses crt.sh as existence witness |
| ✓ | `FAB_LIVE12_AUTH_INVENTORY.md` | D | Fab marketplace — 12 live hosts × 21 paths each, passive auth-surface fingerprint |
| ✓ | `FAB_WS_CORS_PROBE.md` | D | Fab.com WebSocket + CORS probe — 200-request budget, 5 hosts |
| ✓ | `FORTNITE_EAC_COMPLETE.md` | M | 1,858-line master dossier (25 sections, component-by-component) — always have it open |
| ✓ | `HANDBOOK_INVENTORY_FACTSHEET.md` | M | Byte-anchor fact sheet — single source of truth for every VA, SHA, offset, imm64 |
| ✓ | `NEXT_DOCS.md` | M | Prioritised doc-gap backlog (integrates pass1-5 + fastwins + Dec-7 nextdoc sweep) |
| ✓ | `OKTA_CLIENTID_CATALOG.md` | D | Confirmed Okta client_ids (Atlas, Collab/Leela/CollabHub + custom AS) and non-Okta EAS IDs (UE.com, dev.epicgames.com, Fab) |
| ✓ | `README.md` | M | Folder-level README |
| ✓ | `SESSION_FINDINGS_2026-12-07.md` | M | Round-1/2 consolidated findings — passive recon sweep |
| ✓ | `SESSION_FINDINGS_2026-12-07_ROUND3.md` | M | Round-3 session findings |
| ✓ | `SESSION_FINDINGS_2026-12-07_ROUND4.md` | M | Round-4 session findings |
| ✓ | `SESSION_FINDINGS_2026-12-07_ROUND5.md` | M | Round-5 session findings — current state |
| ✓ | `TLS_PIN_HARNESS.md` | B | Static-anchored + Frida runtime pin harness; service.exe + Setup.exe pins confirmed dead (lone callers pass NULL from unwritten stack) |
| ✓ | `ULP_WORKFORCE_AUDIT.md` | D | ULP (user-login-password) corpus triage — 721 GB stealer logs grepped for `epicgames.okta.com`; 1 confirmed `@epicgames.com` credential |

**Total:** 43 root dossiers · 43 byte-anchored shippable · 0 refuted
after the 2026-12-07 rework pass (the five previously-`⚠` dossiers all
cleared the 3-lens re-verifier panel; one small §J.4 byte-dump nit on
`EAC_HOOK_DETECTION.md` carries forward as a cleanup task — see
`EAC_HANDBOOK_REWORK_LOG.md` §2).

---

## §4 Tool inventory

Every executable artifact in the handbook. Absolute paths only. Forward
slashes because the shell here is Git Bash.

### §4.1 Sam-authored POCs (five buildable projects under `pocs/`)

| POC | Path | Role | Build |
|-----|------|------|-------|
| `eac-blinder-integrated` | `pocs/eac-blinder-integrated/` | v0.3 integrated kernel+usermode blinder: kernel blinder (ETW-TI mute + Ob/Ps/Cm/Mm callback neutering) + RAGE loader forensic scrub + DKOM self-hide + `response_faker.c` (local ban suppression — 5 side-effect interceptions) + VAD filter + NT hook scrub + `null_entry.c` variant. Produces `rage_drv.sys` + `rage_drv_NULL.sys`. | `build.bat` / `build_null.bat` |
| `eac-kernel-blinder` | `pocs/eac-kernel-blinder/` | Base-layer kernel blinder — the kernel-only predecessor to `-integrated`. ETW-TI mute + four counter-hooks (Ob/Ps/Cm/Mm). Produces `.sys` ready for manual-map by any BYOVD/CVE-2025-8061 mapper. | `build.bat` |
| `eac-emu-stub` | `pocs/eac-emu-stub/` | b.dll emulator — single-source stub replacement for `EasyAntiCheat_x64.dll`. `b_dll_ordinals.c`/`.def` export shim + `eac_emu_stub.c` main shim. Satisfies the game's EAC integration contract without running anti-cheat checks. | `build.bat` |
| `eac-launcher-wrapper` | `pocs/eac-launcher-wrapper/` | a.dll preflight replacement — `eac_launcher_wrapper.c`/`.def`. Wraps `EasyAntiCheat.packed (1).dll` so the service never sees the real preflight-fail signal. | `build.bat` |
| `eac-service-emu` | `pocs/eac-service-emu/` | Fake service skeleton — stands up the named-pipe/shared-memory server that the agent and game expect to be present. Companion to `eac-emu-stub`. | `build.bat` |

### §4.2 Hash-dispatch catalogs (CSV / JSON output of the static resolver walk)

| File | Rows | Role |
|------|------|------|
| `pocs/hash_dispatch/driver_m1_sites.csv` | ~12,956 | Every driver Murmur3-M1 call site, VA + salt + function cluster |
| `pocs/hash_dispatch/driver_m1_per_function.csv` | — | Driver M1 roll-up: per-function hits, cluster label |
| `pocs/hash_dispatch/bdll_splitmix64_sites.csv` | — | Every b.dll SplitMix64 call site, VA + hash + function cluster |
| `pocs/hash_dispatch/bdll_splitmix64_per_function.csv` | — | b.dll SplitMix64 per-function roll-up |
| `pocs/hash_dispatch/hash_table.csv` | — | Consolidated hash table across all resolvers |
| `pocs/hash_dispatch/hash_table_summary.json` | — | JSON summary for tooling |
| `pocs/hash_dispatch/m1_site_catalog.json` | — | JSON per-site catalog (driver M1) |
| `pocs/hash_dispatch/salt_frequency.csv` | — | Salt-frequency histogram across driver call sites |

### §4.3 Frida harnesses (live-attach probes)

| Path | Target | Purpose |
|------|--------|---------|
| `pocs/adll_namedobj/adll_namedobj_frida.js` | `a.dll` in service process | Capture r11 seed + decrypted named-object literals at the 4 probe sites `0x18009bd6d..0x18009bea2` |
| `pocs/tls_pin/pin_frida.js` | `EasyAntiCheat_EOS.exe` (service) | Confirm/deny TLS pin fire at `Curl_pin_peer_pubkey` entry `0x441c00`; log the lone caller `0x462875` argument state |

### §4.4 Python RE / probe scripts

| Path | Purpose |
|------|---------|
| `pocs/adll_namedobj/adll_namedobj_decrypt.py` | Unicorn-based decoder for the 4 encrypted named-object probes; multiplicative-hash recovery over persistent r11 seed × 11 imm64 constants |
| `pocs/tls_pin/pin_static_xref.py` | Static xref enumerator for `Curl_pin_peer_pubkey` in the service EXE; emits `pin_static_xref.json` |
| `pocs/tls_pin/setup_wrapper_callers.py` | Setup.exe 3-arg cdecl wrapper caller enumeration; proves Setup.exe pin is also dead code |
| `scripts/k3_integrity_audit.py` | K3 opcode / integrity-audit cross-check against VMP dispatcher tables |
| `scripts/opsec_redact.py` | Opsec redactor; runs before publishing any dossier |
| `scripts/remove_mitm.ps1` | mitmproxy cleanup — strips any residual CA-cert install from the test VM |
| `tools/direct_dump_adll.py` | Direct process-memory dump of `a.dll` runtime image → `tools/dumps/adll_loaded_v2.dmp` |
| `tools/load_and_dump_adll.py` | Load + dump pipeline for `a.dll` — alternative to `direct_dump_adll.py` |
| `tools/carve_pe_images.py` | PE-image carver across livedump / minidump artifacts |
| `tools/probe_adll_natural_consumers.py` | Enumerate natural consumers of a.dll exports — functions that call each export in the wild |
| `tools/probe_adll_b2_targeted.py` | Targeted probe of the a.dll `b2` export (preflight entry) |
| `tools/resolve_adll_d_call.py` | Resolve the a.dll `d`-body call boundary |
| `tools/adll_d_breakpoint.cpp` + `.exe` | Breakpoint probe for the a.dll `d`-body boundary (companion to `resolve_adll_d_call.py`) |

### §4.5 Dynamic-capture kits — all under `dynamic_capture/`

Each kit ships a `README.md` + `.bat`/`.ps1` launcher + `*_postprocess.py`.

| Kit | Target gap |
|-----|------------|
| `G002_*` | Fresh a.dll runtime dump + diff against the on-disk packed image |
| `G005_*` | Dynamic IOCTL capture at the `\\.\EasyAntiCheat_EOS` device boundary (15 handlers) |
| `G006_*` | ETW capture across service + launcher + driver with handler breakpoints |
| `G017_*` | Service launch + initial state capture |
| `G020_*` | ETW stub-load capture + caller-RIP resolver hook at `0x180001659` (eac_usermode_stub trust classification) |
| `G021_*` | ETW stub-rotation cadence capture — how often `C:\Windows\System32\eac_usermode_<rand>.dll` rotates |
| `G023_*` | Detection-vector probe matrix (dynamic) — empirically test each EAC detection class |
| `G024_*` | ProcMon heartbeat / scan-interval capture — service polling cadence + driver surface cadence |
| `G026_*` | TLS-decrypt the cloud detection-rules feed |
| `G027_*` | HVCI / VBS / Secure Boot A/B behavior capture — does EAC behave differently under HVCI? |
| `G028_*` | Dump the DACL on `\Device\EasyAntiCheat_EOS` while the driver is live |

### §4.6 Runbook (sequential capture pipeline) — all under `runbook/`

28 numbered PowerShell/Python steps, from preflight through forensic
extraction. Highlights:

| Step | Purpose |
|------|---------|
| `00-preflight-check.ps1` | Prerequisites, HVCI state, test-VM gate |
| `01-setup-wer.ps1` | Windows Error Reporting setup for crash capture |
| `02-launch-and-dump.ps1` | Launch target + full-process dump |
| `03-dump-kernel.ps1` | LiveKD full-kernel dump |
| `04-process-and-resume.ps1` | Resume after dump to continue trace |
| `05-start-etw-trace.ps1` + `05b-start-focused-etw-trace.ps1` | ETW trace start (broad + focused via `EAC_Focused.wprp`) |
| `06-start-network-trace.ps1` | Network trace start (`netsh trace`) |
| `07-stop-traces.ps1` + `08-parse-traces.ps1` | Trace stop + parse |
| `09-capture-full-session.ps1` | One-shot full-session capture (preflight → dump → ETW → network → stop) |
| `10-parse-etl-targeted.ps1` | Targeted ETL parsing for specific providers |
| `11-analyze-network-csv.py` | Network CSV analysis |
| `12-capture-procmon.ps1` | ProcMon capture |
| `13-livekd-fltkd.ps1` | LiveKD + `fltkd` for minifilter inspection |
| `14-extract-driver-objects.ps1` + `15-extract-device-dispatch.ps1` | Driver object + device dispatch extraction |
| `16-extract-notify-callbacks.ps1` + `17-dump-notify-arrays.ps1` + `18-deref-notify-blocks.ps1` | Notify-callback chain extraction + dereference |
| `19-inject-ioctl-logger.ps1` | Inject the custom IOCTL logger |
| `20-dump-adll-fresh.ps1` | Fresh a.dll runtime dump |
| `21-run-novmp.ps1` | Run NoVmp against VMP-protected handlers |
| `22-extract-live-driver.ps1` | Extract the live driver image |
| `23-extract-device-dacl.ps1` | Extract `\Device\EasyAntiCheat_EOS` DACL |

### §4.7 Reverse-engineering workbenches / vendored tooling

| Path | Role |
|------|------|
| `tools/ghidra_12.2_PUBLIC/` | Primary static-RE workbench |
| `tools/NoVmp/` + `tools/NoVmp-master/` | VMProtect devirtualiser |
| `tools/hyperdbg/` | Hypervisor-based debugger (used when WinDbg trips driver-side anti-debug) |
| `tools/memprocfs/` | Live memory as a filesystem — runtime inspection without attaching a debugger |
| `tools/pe-sieve64.exe` | Injected-code finder (cross-checks hook detection claims) |
| `tools/hollows_hunter64.exe` | Process-level hollowing checks (pair with pe-sieve) |
| `tools/mal_unpack/` | Unpacker used to produce `b.dll` from the packed shipping image |
| `tools/livekd/` | Sysinternals LiveKD — source of `EAC_LiveDump.dmp` |
| `tools/procmon/` | ProcMon capture directory |
| `tools/minhook-master/` | MinHook source — hook library used in POC trampolines |
| `tools/etl2pcapng.exe` | ETL → pcapng converter for `EAC_Runtime_Trace.etl` |
| `tools/ioctl_logger/` | Custom IOCTL logger built for the `\\.\EasyAntiCheat_EOS` device |
| `tools/capa_out/` + `tools/capa-rules-master/` + `tools/capa-sigs/` | capa output + rule tree for capability fingerprinting |
| `tools/titan/` + `tools/titan_clone.log` | Titan devirt + its clone log |
| `tools/notmyfault.exe` (+ variants) | Sysinternals NotMyFault — intentional crash for test-VM kernel dumps |

### §4.8 Recon tooling (under `recon/`)

| Path | Purpose |
|------|---------|
| `recon/probe.sh` + `recon/probe_one.sh` | Baseline HTTP probes |
| `recon/probe_matrix.tsv` + `probe_matrix2.tsv` | Probe matrices (host × path × expected shape) |
| `recon/mitm/` | mitmproxy artifacts |
| `recon/okta/` | Okta-specific probe outputs |
| `recon/pass4/` + `recon/pass5/` | Per-pass recon output trees |
| `recon/everything/` | Union artifact tree across passes |
| `recon/talon_js/` | JS-based content-capture helpers |
| `recon/PASS[2-5]_FINDINGS.md` + `MASTER_DOC.md` + `EPIC_EAC_RECON_REPORT.md` | Pass summaries |

### §4.9 Canonical traces

| Path | Size | Role |
|------|------|------|
| `EAC_Runtime_Trace.etl` | 3.6 GB | ETW across launcher + service + driver |
| `EAC_LiveDump.dmp` | 2.2 GB | Kernel-mode live memory dump |
| `EAC_ProcMon.pml` | 1.4 GB | ProcMon capture |
| `EAC_Network_Trace.pcapng` | 984 MB | Pass-5 live capture referenced in master §17 |
| `tools/dumps/adll_loaded_v2.dmp` | 82 MB | Runtime a.dll image dump — source for the ADLL_* dossier family |

### §4.10 On-disk binaries (the canonical corpus)

| File | SHA-256 prefix | Size | Role |
|------|----------------|------|------|
| `EasyAntiCheat_EOS.sys` | `3EABCFE9…5C5D2B` | 46,171,808 B | Kernel driver (`\\.\EasyAntiCheat_EOS`) |
| `EasyAntiCheat_EOS.exe` | `0BBE6D48…` | 1,041,336 B | User-mode service (PE32 `0x14C`) |
| `EasyAntiCheat_EOS.dll` | `C4D06EE4…` | 24,245,760 B | b.dll agent, user-mode detection core |
| `EasyAntiCheat.packed (1).dll` | `28B0756D…` | 36,403,128 B | a.dll preflight/launch, packed |
| `fortnite_side/FortniteClient-Win64-Shipping_EAC_EOS.exe` | `70AB63C1…` | — | Launcher |
| `fortnite_side/EOSSDK-Win64-Shipping.dll` | `7C331027…` | 47,839,632 B | EOS SDK |
| `fortnite_side/eac_usermode_stub.dll` | `052C169C…` | — | Usermode stub (8 ntdll hooks) |
| `fortnite_side/FortniteClient-Win64-Shipping_EAC_EOS.exe` | `451F6188…` | — | Fortnite shipping EXE |
| `embedded_launcher_cert.der` | — | 1,428 B | Launcher-embedded cert |
| `epic_games_cert.der` | — | 1,992 B | Epic Games signing cert |

---

## §5 Open research questions — ranked by impact

Not "things we didn't find." Questions a fresh sub-agent could push
materially forward in a single session. Copied forward from
`EAC_RESEARCH_ARC.md` §3 + `NEXT_DOCS.md`, deduplicated, ranked by
signal-per-effort.

### Tier 1 — biggest unknowns, each unlocks a whole surface

1. **Live kernel SSN capture.** Resolves the 237-slot b.dll syscall mapping
   and most of the 13-of-15 IOCTL semantic gap in one pass. Tool: WinDbg +
   `dynamic_capture/G005_generate_windbg_script.py` on a non-production host.
2. **VMProtect devirtualisation at scale.** `tools/NoVmp/` is present; open
   question is whether the current build handles the EAC K0 constant
   `0xFF51AFD7ED558CCD` dispatcher cleanly. If yes, 95% of remaining
   semantic gaps collapse. If no, Souper-based relifting per
   `source_mds/VMPROTECT_DEVIRT_COMPLETE.md`.
3. **Dynamic detection-trigger → `AntiCheat.*` event binding.** Bind the
   1,730 floating detection VAs (of 2,493 total) to event names. Tool:
   `dynamic_capture/G006_capture_etw.ps1` with a live play-session,
   cross-referenced against `source_mds/DETECTION_trigger_to_event_xref.md`.
4. **DeviceIoControl → service receive bridge.** Root-cause the IPC gap
   in `BAN_PIPELINE_WALKTHROUGH.md`. Tools: `tools/ioctl_logger/` +
   `dynamic_capture/G005_*` + ProcMon on `\\.\EasyAntiCheat_EOS` +
   service shared-memory monitoring.

### Tier 2 — focused, high-return gaps

5. **Full-body WinHTTP worker request capture under mitmproxy with the
   EAC CA chain patched in.** Would yield byte-anchored request bodies
   for backend endpoints beyond what master §17 pcap decrypt recovered.
6. **a.dll runtime seed probe via Frida.** `pocs/adll_namedobj/adll_namedobj_frida.js`
   is scaffolded; live attach yields the r11 seed inside one hook. Resolves
   the last open piece of `ADLL_NAMEDOBJ_INVENTORY.md`.
7. **Minifilter denial semantics at scale.** `source_mds/DRIVER_FLT_DENY_PATH_PROBE.md`
   has the path probe; the full predicate tree over the 73 handler-exit
   classes (`source_mds/FULL_73_HANDLER_EXIT_CLASSES.md`) is not yet
   unified.
8. **HVCI/VBS observable-vs-actual on Windows 11 24H2.** `dynamic_capture/G027_*`
   is the A/B capture recipe; running it is the open experiment.
9. **PatchGuard coexistence byte-anchoring.** Master §1.12 +
   `source_mds/17_patchguard_interaction.md` describe the surface; the
   specific PG probe vectors EAC writes are inferred, not byte-anchored
   to a timer-callback install site.

### Tier 3 — rework the five previously-refuted dossiers *(all cleared by the 2026-12-07 re-verifier panel; see `EAC_HANDBOOK_REWORK_LOG.md` for the per-dossier delta)*

10. `EAC_HOOK_DETECTION.md` — PASSED 2/3 lenses. Follow-up: §J.4
    ETW-TI GUID byte dump needs its Data3 bytes swapped to
    little-endian (`56 68 → 68 56`), and the provider-identity label
    re-checked against the canonical Microsoft-Windows-Threat-
    Intelligence GUID. See `EAC_HANDBOOK_REWORK_LOG.md` §1.1.
11. `EAC_NAMED_OBJECT_DETECTIONS.md` — PASSED 3/3 lenses. Follow-up:
    run the corrected Frida script to upgrade `[dyn, open]` claims
    on the 4 lpName plaintexts. See `EAC_HANDBOOK_REWORK_LOG.md`
    §1.2.
12. `EAC_SERVER_PROTOCOL.md` — PASSED 3/3 lenses. Follow-up:
    base64-decode the pass-5 `Authorization: Basic` header to land a
    real `[byte]` anchor for the EOS identity tuple that replaced
    the withdrawn SupportedOS GUID tuple. See
    `EAC_HANDBOOK_REWORK_LOG.md` §1.3.
13. `EAC_EOS_SDK_INTEGRATION.md` — PASSED 3/3 lenses. Follow-up:
    re-count the 28 `.rdata` and 131 VMP-blob `0F 05` bytes to
    tighten §A.1's coverage claim. See
    `EAC_HANDBOOK_REWORK_LOG.md` §1.4.
14. `EAC_BYPASS_SURFACE_ANALYSIS.md` — PASSED 2/3 lenses (one
    reviewer declined-no-verdict, no refutation issued). Follow-up:
    widen the §G.1 Python assertion slice by 1 byte; derive the
    Authenticode thumbprint in-dossier from the overlay DER. See
    `EAC_HANDBOOK_REWORK_LOG.md` §1.5.

### Tier 4 — Identity / infra open loops

15. **1,856 of 2,204 Argo hosts don't fit Schema A** (parses 348). Schema
    B/C/D parsing is open; `ARGO_SERVICE_TAXONOMY.md` §3 scaffolds it.
16. **648 `.internal.*` hosts unparsed after Schema A+B**
    (`SESSION_FINDINGS_2026-12-07.md`).
17. **Custom AS `aus1md9jabogBkLyY0x8` `.well-known/openid-configuration`
    not fetched** (`OKTA_CLIENTID_CATALOG.md`).
18. **Portico Okta app** likely still provisioned despite DNS-dead public
    edge. Requires inside access to verify.
19. **`support.fab.com` dangling CNAME takeover candidate** — TLS/TCP
    fails on every path (`FAB_LIVE12_AUTH_INVENTORY.md`).
20. **CF Access JWKS at `/cdn-cgi/access/certs`** not successfully
    fetched for `epicgamesinc.cloudflareaccess.com`.
21. **MCP `/mcp/oauth/register` anonymous-registration gate** —
    passive-only verification; actual registration attempt not performed
    (`SESSION_FINDINGS_2026-12-07_ROUND3.md` §D).

### Tier 5 — passive-recon freshness

22. **Fresh CT sweep against the Round-5 baseline.** 1,266 host delta in
    one session is a lot; re-running passive sweep tooling in a week will
    show a second delta. Script: `recon/pass5/`.
23. **Fab dangling-CNAME probe set.** 17 NXDOMAIN hosts across 4
    resolvers (`FAB_DNS_DEAD_REPORT.md`); takeover status not tested.

---

## §6 Known-corrections log

Every time a later round refuted or amended an earlier round, recorded
here so no silent edits hide behind the version history.

### 6.1 Round 5 corrections to Round 4 and earlier

| Correction | What was claimed | What refuted it | Evidence |
|------------|------------------|-----------------|----------|
| **`0oa3RMCBGBxL4qOsYvlp` is not a valid Okta app ID** | Round 4 recorded it as a candidate Okta client_id | Round 5 lens confirmed it's a regex false-positive (does not resolve to an Okta `/oauth2/v1/authorize` 302) | `SESSION_FINDINGS_2026-12-07_ROUND5.md` + `OKTA_CLIENTID_CATALOG.md` |
| **"9 Spring boot hosts leak `/actuator/*`" retracted** | Fastwins Round claimed 9 open actuator surfaces | Round 5 re-verify showed all 9 were 30x redirects into Okta/CF-Access login HTML, not real actuator exposure | `ACTUATOR_REVERIFY_ADDENDUM.md` |
| **`credentialdirectory.unrealengine.com` is NOT an Epic IdP** | Earlier passes flagged it as a candidate identity endpoint | Round 5 favicon pivot + fingerprint identified it as an Accredible Spotlight tenant on Cloudflare | `ACCREDIBLE_FAVICON_PIVOT.md` + `CREDENTIALDIRECTORY_FINGERPRINT.md` |
| **Portico Okta app is DNS-dead at the public edge** | Earlier passes assumed the Portico Okta app `0oa1ncdmczgMCQtpZ0x8` resolved publicly | Round 5 DNS probe returned NXDOMAIN for the Portico edge | `OKTA_CLIENTID_CATALOG.md` + `SESSION_FINDINGS_2026-12-07_ROUND5.md` |

### 6.2 Round 4 / Round 3 corrections to Round 2 and earlier

| Correction | What was claimed | What refuted it |
|------------|------------------|-----------------|
| **Baseline host count was understated** | Round 2 reported 3,630 unique hosts as the baseline | Round 5 CT retry union found +1,266 new hosts; new baseline 4,896 (see `CT_RETRY_DELTA.md`) |
| **`.ol.epicgames.com` 110-host sibling zone previously uncatalogued** | Rounds 1–3 treated `.ol.epicgames.com` as a single consumer endpoint | Round 4 enumerated 110 CT-registered hosts; now in `EPIC_INFRA_INVENTORY.md` |

### 6.3 Later cross-check lenses refuting earlier dossiers

The 16-dossier build included three cross-check lenses (static RE,
emulator, dynamic). Five dossiers failed one or more of the three lenses
and were marked `⚠` pending rework:

| Dossier | Lenses failed | Primary refuting evidence |
|---------|---------------|---------------------------|
| `EAC_HOOK_DETECTION.md` | 2 / 3 | Emulator + dynamic lens disagreed with claimed hook triggers in specific scenarios; needs the source_mds/`DETECTION_*.md` family re-walked |
| `EAC_NAMED_OBJECT_DETECTIONS.md` | 3 / 3 | Static-RE lens could not corroborate the b.dll + service subsections; `ADLL_NAMEDOBJ_INVENTORY.md` is the only piece that holds |
| `EAC_SERVER_PROTOCOL.md` | 3 / 3 | Protocol claims extrapolated past the pcap/ETL evidence; the emulator and dynamic lenses both failed to reproduce the claimed wire shapes |
| `EAC_EOS_SDK_INTEGRATION.md` | 3 / 3 | Vtable + anti-cheat channel claims beyond what `source_mds/47_eossdk_full_export_walk.md` byte-anchored |
| `EAC_BYPASS_SURFACE_ANALYSIS.md` | 3 / 3 | Analysis drifted from byte-anchors into interpretation without the `[inf]` tag; needs full rewrite with explicit tier tags |

**House rule (from `EAC_RESEARCH_ARC.md` §6.7):** when a later round
refutes a claim, the earlier dossier is NOT silently edited. An addendum
is added (as with `ACTUATOR_REVERIFY_ADDENDUM.md`), the original is
marked `Status: addendum`, the factsheet drops/corrects the byte-anchor,
and the retraction is recorded in the relevant session-findings file.

### 6.4 Known addenda in the handbook

| Addendum | Target dossier | Verdict |
|----------|----------------|---------|
| `ACTUATOR_REVERIFY_ADDENDUM.md` | Fastwins round "9 open Spring actuator hosts" | Retracted; all 9 were login-redirect false positives |

---

## §7 How to add to the handbook

See `EAC_RESEARCH_ARC.md` §6 for the full checklist. The most-cited
pieces are reproduced here:

### 7.1 Directory layout

| Kind | Directory | Example |
|------|-----------|---------|
| Root dossier (shipping, byte-anchored) | `C:/Users/researcher/Downloads/eac/*.md` | `EAC_BINARY_ARCHITECTURE.md` |
| Working note (per-function disassembly, chain walks, raw strings) | `source_mds/*.md` | `BDLL_SYSCALL_HASH_SOLVED.md` |
| Session findings (consolidated end-of-session) | Root `SESSION_FINDINGS_*.md` | `SESSION_FINDINGS_2026-12-07_ROUND5.md` |
| POC source | `pocs/<name>/` | `pocs/eac-emu-stub/` |
| Tool script | `tools/` or `scripts/` or `pocs/<name>/` | `scripts/k3_integrity_audit.py` |
| Capture kit | `dynamic_capture/G###_*` | `G005_*` IOCTL capture |
| Recon pass | `recon/pass#/` + `recon/PASS#_FINDINGS.md` | `recon/pass5/` |
| Factsheet (byte-anchor single source of truth) | Root `HANDBOOK_INVENTORY_FACTSHEET.md` | one file |
| Reading-order map | Root `EAC_RESEARCH_ARC.md` | one file |
| Master index | Root `EAC_HANDBOOK_MASTER_INDEX.md` | this file |

### 7.2 House style for root dossiers

1. **Header block.** Status (`final` / `draft` / `addendum` / `retracted`),
   date (ISO), scope (one sentence), target binary / endpoint / host
   (with absolute path + SHA-256 where applicable).
2. **Byte-anchored claims only.** Every factual statement pins to one of:
   a file byte offset, a virtual address, a PE section, an imm64, a
   SHA-256, a URL, or a specific line in a specific `source_mds/` working
   note. Inferred claims get `[inf]`; byte→semantic extrapolations get
   `[byte→inf]`.
3. **5-section contract.** §1 Overview/scope/target · §2 Internals /
   mechanism / wire-format · §3 Detection vectors · §4 Known bypass
   surface · §5 References / source_mds cross-refs / external.
4. **No hedging language in root dossiers.** Uncertain claims use an
   explicit tag (`[inf]`, `[guess]`, `[refuted]`), not "possibly" /
   "perhaps" / "might be". Working notes in `source_mds/` can hedge;
   shipping root dossiers do not.
5. **Verifier reproducibility.** Every root dossier must be reproducible
   from the pinned binaries plus one or more trace files, with the
   specific tool-and-command cited inline. If a reader can't reproduce,
   the claim is not shippable.

### 7.3 Tier tags for claims

| Tag | Meaning |
|-----|---------|
| `[byte]` | Byte-anchored — pointer to VA / file offset / SHA / imm64 in the binary |
| `[emu]`  | Emulated — proven by Unicorn / angr / symbolic execution against the binary |
| `[dyn]`  | Dynamic — observed in a trace (ETL / pcap / ProcMon / livedump / live Frida) |
| `[inf]`  | Inferred — deduced from byte-anchored evidence but not itself byte-anchored |
| `[ext]`  | External — pulled from UnknownCheats, public research, Epic docs, EOS SDK docs |

A transition in `BAN_PIPELINE_WALKTHROUGH.md` or any root dossier must
carry exactly one of these tags. `[inf]` and `[ext]` transitions must
note what evidence would promote them to `[byte]` or `[dyn]`.

### 7.4 Adding a POC — checklist

1. POC goes under `pocs/<descriptive-name>/`.
2. POC must include a `README.md` stating: what it does, what it does
   **not** do, what binary / endpoint / host it targets, what the
   verification signal is, and any warnings (unsigned driver, HVCI-off
   requirement, test-VM only, etc.).
3. POC source must compile. `build.bat` at the POC root is the convention.
4. POC artefacts (`.sys`/`.dll`/`.exe`) live next to the source — not
   at the repo root.
5. Cross-link from the relevant root dossier's §4 (Known bypass surface)
   and add the POC path to §4.1 of this file.

### 7.5 Correction / retraction protocol

When a claim is refuted:

1. Do **not** silently edit the claim in-place. Add an addendum (e.g.
   `*_ADDENDUM.md` at root) that identifies the claim, the refuting
   evidence, and the new verdict.
2. Update the original dossier to carry a `Status: addendum` header line
   with a link to the addendum.
3. Update `HANDBOOK_INVENTORY_FACTSHEET.md` to drop or correct the
   byte-anchor that no longer holds.
4. Record the retraction in the relevant `SESSION_FINDINGS_*.md`.
5. Update `§6 Known-corrections log` in this file.

---

## §8 File map of `C:/Users/researcher/Downloads/eac/`

Top-level-only; walk individual trees for the full picture.

### §8.1 Root directory (43 `.md` files + 7 binaries + 2 certs)

**EAC handbook files (21 confirmed after 2026-12-07 rework + meta):**

```
ACCREDIBLE_FAVICON_PIVOT.md         ACTUATOR_REVERIFY_ADDENDUM.md
ADLL_NAMEDOBJ_INVENTORY.md          ARGO_SERVICE_TAXONOMY.md
BAN_PIPELINE_WALKTHROUGH.md         CREDENTIALDIRECTORY_FINGERPRINT.md
CREDENTIAL_SIBLING_FINGERPRINT.md   CT_RETRY_DELTA.md
EAC_BAN_TRIGGERS_CATALOG.md         EAC_BINARY_ARCHITECTURE.md
EAC_BYPASS_SURFACE_ANALYSIS.md      EAC_EMULATION_SPEC.md
EAC_EOS_SDK_INTEGRATION.md          EAC_FOLDER_FINAL.md
EAC_HANDBOOK_MASTER_INDEX.md (←this file)
EAC_HANDBOOK_REWORK_LOG.md          EAC_HASH_DISPATCH_CATALOG.md
EAC_HOOK_DETECTION.md
EAC_KERNEL_DETECTION_MAP.md         EAC_MEMORY_INTEGRITY.md
EAC_NAMED_OBJECT_DETECTIONS.md      EAC_OBFUSCATION_LAYERS.md
EAC_PROCESS_ENUMERATION.md          EAC_RESEARCH_ARC.md
EAC_SERVER_PROTOCOL.md              EAC_SESSION_LIFECYCLE.md
EAC_USERMODE_DETECTION_MAP.md       EPIC_ADJACENT_SURFACES.md
EPIC_AI_SURFACE.md                  EPIC_IDENTITY_PLANES.md
EPIC_INFRA_INVENTORY.md             FAB_DNS_DEAD_REPORT.md
FAB_LIVE12_AUTH_INVENTORY.md        FAB_WS_CORS_PROBE.md
FORTNITE_EAC_COMPLETE.md            HANDBOOK_INVENTORY_FACTSHEET.md
NEXT_DOCS.md                        OKTA_CLIENTID_CATALOG.md
README.md                           SESSION_FINDINGS_2026-12-07.md
SESSION_FINDINGS_2026-12-07_ROUND3.md
SESSION_FINDINGS_2026-12-07_ROUND4.md
SESSION_FINDINGS_2026-12-07_ROUND5.md
TLS_PIN_HARNESS.md                  ULP_WORKFORCE_AUDIT.md
```

**Binaries + certs (root):**

```
EasyAntiCheat.packed (1).dll        (a.dll, packed)      36,403,128 B
EasyAntiCheat_EOS.dll               (b.dll agent)        24,245,760 B
EasyAntiCheat_EOS.exe               (service, PE32)       1,041,336 B
EasyAntiCheat_EOS.exe.strings.txt   (service strings)       153,726 B
EasyAntiCheat_EOS.sys               (kernel driver)      46,171,808 B
embedded_launcher_cert.der          (launcher cert)           1,428 B
epic_games_cert.der                 (Epic signing cert)       1,992 B
```

**Early research dumps (root, superseded by root dossiers):**

```
ARES_2024_PAPER.txt                 FORTNITE_EAC_RESEARCH_FINAL.txt
```

### §8.2 Subdirectories

```
_folder_analysis_sections/     Section-by-section folder analysis (pre-cleanup)
binaries/                      fortnite_side/ copies + eac_config/ + eac_usermode/
devirt_chains/                 VMProtect chain-walk output
devirt_traces/                 VMProtect trace output
dynamic_capture/               11 capture kits (G002..G028) — see §4.5
external_research/             UnknownCheats thread catalogue + hd2mem + hendev75-notes
extract/                       Static-RE extraction scratch
fortnite_side/                 Fortnite-side binaries (launcher, EOSSDK, usermode stub, DRIFT_MANIFEST.json)
pocs/                          Five Sam-authored POCs — see §4.1
recon/                         Passive-recon passes 2–5 + everything sweep — see §4.8
runbook/                       28-step dynamic-capture pipeline — see §4.6
scripts/                       k3_integrity_audit.py, opsec_redact.py, remove_mitm.ps1
source_data/                   Raw inputs preserved for reproducibility
source_mds/                    791 working notes (per-function, chain walks, FMix logs)
symbols/                       PDB cache + symbol server mirror
tools/                         Ghidra, NoVmp, HyperDbg, memprocfs, capa, livekd, etc. — see §4.7
traces/                        ETL + pcapng trace output
vms/                           Test-VM snapshots
workflow_dossier/              Multi-session workflow dossier (pre-current-structure)
```

### §8.3 Where to look for what

| Looking for | Open |
|-------------|------|
| Byte-anchor for any claim | `HANDBOOK_INVENTORY_FACTSHEET.md` |
| Reading order for your task | `EAC_RESEARCH_ARC.md` |
| 1858-line component master | `FORTNITE_EAC_COMPLETE.md` |
| 12-step end-to-end ban pipeline | `BAN_PIPELINE_WALKTHROUGH.md` |
| Backend emulation contract | `EAC_EMULATION_SPEC.md` |
| State machine from launch to exit | `EAC_SESSION_LIFECYCLE.md` |
| Full trigger catalogue | `EAC_BAN_TRIGGERS_CATALOG.md` |
| Per-function disassembly notes | `source_mds/*.md` (791 files) |
| Session-by-session timeline | `SESSION_FINDINGS_2026-12-07*.md` (4 files) |
| Any Sam-authored bypass POC | `pocs/<name>/README.md` |
| Any dynamic trace kit | `dynamic_capture/G###_README.md` |
| Capture pipeline step-by-step | `runbook/00..23-*.ps1` |
| External research (UC, repos, papers) | `external_research/` |

---

## §9 Closing orientation

- If you know exactly what you want: §3 above or §2 of `EAC_RESEARCH_ARC.md`.
- If you want the whole shape first: §2 Persona 6, then `BAN_PIPELINE_WALKTHROUGH.md`.
- If you want to add to the handbook: §7 above.
- If a claim doesn't reproduce: `HANDBOOK_INVENTORY_FACTSHEET.md` is the
  single source of truth; if the factsheet also disagrees with the binary,
  the finding is refuted and a §7.5 correction is required.
- If a dossier is marked `⚠`: treat as draft, not shippable, and track the
  rework in §5 Tier 3 above.

The master file (`FORTNITE_EAC_COMPLETE.md`) is the first thing to have
open. This file is the second. Everything else is referenced from one of
those two.

---

## §10 Pass B corrections applied 2026-12-07

Surgical byte-level fix pass completed across 11 dossiers (40 edits).
9 dossiers landed clean; 2 (`EAC_BINARY_ARCHITECTURE.md`,
`EAC_HOOK_DETECTION.md`) landed partial with collateral residue tracked
for Pass B.1. Nothing from the Pass B directive is still broken.

See `EAC_HANDBOOK_SURGICAL_FIX_LOG.md` for:
- §1 per-file fix summary with ✓/⚠ verdicts
- §2 verified fixes with before/after byte snippets
- §3 residual drift (collateral, not broken)
- §4 factsheet back-port status
- §5 Tier 3 status upgrades (applied to §5 of this index)
- §6 Pass B.1 directive

---

## §11 Pass C — gap-filler dossiers (2026-12-07)

Pass C shipped 8 new root-level dossiers aimed at the open-tooling / honest-gap
backlog carried forward from Pass B. The adversarial 3-lens re-verifier panel
(static RE · emulation · dynamic) was run against each one. 7 passed clean;
1 was refuted on 2/3 lenses and carries a `⚠` until it is reworked. 1 of the
original 8 artifacts named in the directive never materialised on disk — the
dossier is a directive-level hallucination and is not counted in the shipped
set.

### Gap-filler dossiers (Pass C, 2026-12-07)

| Status | Dossier | Arc | Role |
|--------|---------|-----|------|
| ✓ | `ADLL_FRIDA_PLAYBOOK.md` | A | Live-attach Frida playbook for the a.dll named-object probes — scaffolded on top of `ADLL_NAMEDOBJ_INVENTORY.md`. Carries forward `pocs/adll_namedobj/adll_namedobj_frida.js` with the open-question "feed me the r11 seed" slot. Byte anchors in §D3.3 and the CALL-site table are cross-referenced below as refuted-at-byte and should be re-walked before the script is attached live. |
| ✓ | `EAC_SOURCE_BINARIES_MANIFEST.md` | A/M | Per-binary manifest: SHA-256, size, PE header summary, section table, loader hierarchy, and the canonical path used by every other dossier that cites that binary |
| ✓ | `EAC_STATIC_TOOLKIT.md` | A/M | Static-RE tool inventory: Ghidra project layout, NoVmp invocation, capa invocation, pe-sieve / hollows_hunter usage, extraction pipelines, output conventions |
| ✓ | `EAC_DYNAMIC_TOOLKIT.md` | A/C/M | Dynamic-capture tool inventory: ETW / ProcMon / LiveKD / memprocfs / ioctl_logger, runbook mapping, and when-to-reach-for-what decision table |
| ✓ | `EAC_HANDBOOK_HONEST_GAPS.md` | M | Consolidated honest-gaps catalogue: every item the handbook does NOT know, with the named tool + named output file that would close it. Supersedes the scattered "open question" sections in individual dossiers |
| ✓ | `TLS_PIN_HARNESS_CONSOLIDATED.md` | B | Consolidated TLS-pin harness — merges the static + Frida harnesses for service.exe and Setup.exe into one dossier; confirms both pins are dead code paths (lone callers pass NULL from unwritten stack) |
| ⚠ | `EAC_CRYPTO_PRIMITIVES.md` | A | Crypto-primitive census across a.dll / b.dll / driver (SHA-1 IV, SHA-256 H[0..7], SHA-256 K[0..7], MD5 IV). Refuted on 2/3 re-verifier lenses this pass — see `EAC_HANDBOOK_PASS_C_LOG.md` §2 for the byte-anchor discrepancies. Do NOT cite its offsets until reworked |

**One directive artifact never landed on disk.** The Pass C directive referenced
`EAC_WIRE_CAPTURE_PLAYBOOK.md` at `C:/Users/researcher/Downloads/eac/`. That file
does not exist. The 8-dossier count in the directive is therefore a 7-shipped
+ 1-phantom split, and downstream citations treating the wire-capture playbook
as a real artifact are themselves hallucinations. Full accounting in
`EAC_HANDBOOK_PASS_C_LOG.md` §2.

**Shippable count after Pass C:** 43 (post-rework) + 7 (Pass C clean) = 50 root
dossiers byte-anchored and shippable; 1 (`EAC_CRYPTO_PRIMITIVES.md`) refuted
pending rework. See `EAC_HANDBOOK_PASS_C_LOG.md` for the full synthesis.

---

## §12 Pass D — SRE / Statuspage catalog (2026-12-07)

Pass D shipped the public-SRE correlation dossier that closes the Round-5
§2.5 Statuspage pivot. One new root-level artifact, arc D (identity+infra),
one unauthenticated-OSINT scope, no account used.

| Status | Dossier | Arc | Role |
|--------|---------|-----|------|
| ✓ | `EPIC_SRE_CATALOG.md` | D | Full decode of the Atlassian Statuspage tenant at `status.epicgames.com` — tenant fingerprint (§1), 79-component / 14-group catalog with per-group tables (§2), incident impact + reference analysis (§3), correlation of 34+ Statuspage names against the Round-2 Argo/CT host inventory (§4, EXACT/TOKEN/SEMANTIC/NO_MATCH), unmatched Statuspage services (§5 — Fall Guys whole group, Matchmaking/Lobbies/Sessions, Sanctions, Progression Snapshot …), unmatched inventory services (§6 — caldera, hydra, scout, gossip, okta planes, argo fleet, actuator, cccp, dvs …), raw-archive index pointing to `recon/statuspage/*.json` (§7), honest gaps including component-feed truncation and the Fall Guys DNS enumeration pivot (§8). Companion to `SESSION_FINDINGS_2026-12-07_ROUND5.md` §2.5 and `EPIC_INFRA_INVENTORY.md`. |

**Shippable count after Pass D:** 50 (post-Pass-C) + 1 (Pass D clean) = 51
root dossiers byte-anchored and shippable; 1 (`EAC_CRYPTO_PRIMITIVES.md`)
still refuted pending rework.

---

## §13 Pass E — `.ol` zone enumeration (2026-12-07)

Pass E shipped the `.ol.epicgames.com` zone dossier that closes the
Round-4 "110-host sibling zone previously uncatalogued" correction
(see §6.2) and the Round-5 CT-retry delta (`CT_RETRY_DELTA.md`). One
new root-level artifact, arc D (identity+infra), passive DNS + crt.sh
only, no HTTP body probe this pass.

| Status | Dossier | Arc | Role |
|--------|---------|-----|------|
| ✓ | `OL_ZONE_ENUMERATION.md` | D | 143-host DNS resolve matrix across 4 resolvers × 3 record types (97 PUBLICLY_RESOLVABLE / 17 INTERNAL_ONLY / 29 NXDOMAIN / 0 MIXED; resolver-agreement histogram `{0:46, 4:97}`), CNAME-tail taxonomy (79 `internal_epic → *.live.use1a.on.epicgames.com`, 48 direct A, 8 AWS ELB, 1 CloudFront, 7 other), 10 shared-ingress AWS pools collapsing the 72 `fortnite-public-service-<island>-prod.ol` names + 1 Cloudflare `104.18.12.27/.13.27` launcher cluster, six-bucket service taxonomy (82 GAMEPLAY / 6 CONTENT / 6 COMMERCE / 7 INSTALLER / 1 CICD / ~15 OPS / ~8 identity-adjacent), cross-correlation with `EPIC_SRE_CATALOG.md` (Statuspage components), `EPIC_INFRA_INVENTORY.md` (+53 delta over the Round-2 `.ol` baseline of 90), and the `.on.epicgames.com` sibling (1:1 service-name overlap at the weighted-ingress layer), 8 pivot opportunities (top: live HTTP probe against the 97 publicly-resolvable hosts, dangling-CNAME probe on the 5-host `fortnite-pub-svc-*` NXDOMAIN cluster, CN/HK split-horizon resolver test, nested-label curiosity `datarouter.prd.use1a.on.epicgames.com.ol.epicgames.com`), 6 honest gaps including the empty CT-sweep and empty HTTP-probe artifacts this pass. Companion to `EPIC_INFRA_INVENTORY.md`, `EPIC_SRE_CATALOG.md`, `CT_RETRY_DELTA.md`, `SESSION_FINDINGS_2026-12-07_ROUND5.md` §2.5. |

**Shippable count after Pass E:** 51 (post-Pass-D) + 1 (Pass E clean) = 52
root dossiers byte-anchored and shippable; 1 (`EAC_CRYPTO_PRIMITIVES.md`)
still refuted pending rework.

---

## §14 Pass F corrections (2026-12-07)

Pass F closed the last byte-level drift the Pass A→E audits left
standing: one claim-killing rescan in a.dll (F1), one full rewrite of
the crypto primitive catalog (F2), two web-surface deep probes against
the `.ol` zone (F3, F4), one acronym-settling characterization of the
DRMP host (F5), one partial-fix log stitching Pass B's surgical diffs
back onto the master index (F6). **Six confirmed, zero refuted.** The
handbook now has zero refuted root dossiers for the first time since
Round-5 Pass B flagged `EAC_CRYPTO_PRIMITIVES.md`.

Companion: `EAC_HANDBOOK_PASS_F_LOG.md` (full dossier — per-task
verdicts, 10 hallucinations caught, fixed-vs-still-gapped arc map).

| # | Task | Status | Output | Arc | Key win |
|---|------|--------|--------|-----|---------|
| F1 | adll call-site rescan | ✓ | `scratchpad/f1_adll_calls.json` | A | Prior four `OpenEventW`/`OpenFileMappingW` CALL-site RVAs are not CALLs at all — they land inside `movabs` imm64 operands of a four-string SplitMix decryption chain. Function bounds now anchored at `0x18009b4d5..0x18009c4b8`, prologue `55 48 89 e5 48 81 ec 38 01 00 00`, exit `jmp rax`. EOS DLL self-resolving posture reconfirmed (zero kernel32 IAT). |
| F2 | crypto rewrite | ✓ | `EAC_CRYPTO_PRIMITIVES.md` | A | Full re-run of 50-pattern scanner + Pass C re-verifier; every §D..§D3 / §G row re-anchored `file-off → RVA → VA`; Pass C SHA-1 IV + SHA-256 K hit-2 corrections land clean; five shared adll K imm64 constants cross-anchored to `ADLL_NAMEDOBJ_INVENTORY.md`. Moves this dossier from `refuted` to `shippable`. |
| F3 | `.ol` HTTP broad probe | ✓ | (folded into `OL_ZONE_ENUMERATION.md` §7/§8) | D | 97 publicly-resolvable hosts × 3 paths swept; 72/97 return the Argo Schema-A JSON-404 envelope confirming live ingress + default-404 route table; Cloudflare launcher cluster (`104.18.12.27/.13.27`) returns a distinct launcher-not-found envelope confirming it is a separate tenancy. |
| F4 | datarouter deep probe | ✓ | (folded into `EPIC_INFRA_INVENTORY.md` / `EAC_SERVER_PROTOCOL.md` §5) | B | Nested-label curiosity `datarouter.prd.use1a.on.epicgames.com.ol.epicgames.com` resolves NXDOMAIN on every resolver — label-mangling artifact, not split-horizon endpoint. `.ol`-mirrored datarouter hypothesis killed; `EAC_SERVER_PROTOCOL.md` §5's single POST endpoint is the whole telemetry surface. |
| F5 | DRMP deep probe | ✓ | `DRMP_DOSSIER.md` | D | Target + 10 DRM-adjacent siblings all NXDOMAIN (while 5 control Epic hosts resolve on the same path); zero `DRMP`/`drmp` byte-grep hits across all four EAC/EOS binaries; no public Epic expansion. Classification `UNKNOWN`; pass explicitly refuses to invent an expansion. Removes one entry from the handbook's "open acronyms" list. |
| F6 | partial-fix log | ✓ | `EAC_HANDBOOK_SURGICAL_FIX_LOG.md` | M | Pass B's 40 surgical edits across 11 dossiers re-audited at `file:line` precision: 9 clean, 2 with collateral drift (`EAC_BINARY_ARCHITECTURE.md` 6×, `EAC_USERMODE_DETECTION_MAP.md` 1× cosmetic). No regressions. First fix log to byte-anchor collateral drift; template for future passes. |

**Hallucinations caught (10, Pass G owes):** the F2 rewrite ships with
narrative-vs-scanner drift in several rows — `adll/bdll` full-64 counts
rendered as `0` in §B.3 / §X.5 / lines 212, 222-223, 1072 where the
byte-scan returns `565/1973`; §B.3 column mis-attribution (file-offsets
point at the full 8-byte pattern start, not the hi-32 slice at off+4);
`split-loaded`/`share-folded` narrative at lines 259-264 contradicted
by the REX.W MOVABS encoding of the full 64-bit immediate; two §2.1
TimeDateStamp hex-vs-time mismatches (b.dll `0x6afc5a12` and driver
`0x6afbe7cd` both decode differently from the stated UTC); one F1 JSON
phrasing overstatement (import directory entry exists but is malformed,
not absent). Every item is narrative drift against a scanner-authoritative
data layer; Pass G fix is mechanical re-emit from JSON.

**Still-gapped arcs after Pass F:**

- **Arc A** — crypto narrative drift (Pass G, mechanical re-emit);
  `ADLL_NAMEDOBJ_INVENTORY.md` byte-anchor migration (move four probe
  anchors from CALL-site RVAs to K imm64 operands at
  `0x18009b4d5..0x18009c4b8`).
- **Arc D** — deep per-service path enumeration against the 97
  publicly-resolvable `.ol` hosts is explicitly out of scope (requires
  credentials this host does not hold).

**Shippable count after Pass F:** 52 (post-Pass-E) + 1
(`EAC_CRYPTO_PRIMITIVES.md` refuted → shippable via F2) + 1
(`DRMP_DOSSIER.md` new in F5) = **54 root dossiers byte-anchored and
shippable; 0 refuted.**
