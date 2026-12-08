# EAC Research Arc — How To Use This Handbook

**Status:** final · 2026-12-07
**Scope:** The map. Not an analysis dossier — the document that tells you which
dossier to open for which question, in which order, and with which tool.
**Companion inventory:** `C:\Users\researcher\Downloads\eac\HANDBOOK_INVENTORY_FACTSHEET.md`
(single-source fact sheet; every byte-anchor the arcs below cite is written out there).

Everything in this file is a pointer. The analysis lives in the dossiers it
points at. Read this first if you are new to the folder, lost in the folder,
or adding to the folder.

---

## 0. The handbook at a glance

The EAC research tree splits cleanly into four research domains and one
meta-layer:

```
EAC HANDBOOK
├── BINARY   — kernel driver + user-mode modules reversed to byte-anchors
├── NETWORK  — HTTPS/TCP/UDP wire protocol + CDN + EOSSDK integration
├── BACKEND  — Epic infra: Okta/CF Access/Argo-CD/AI plane + sibling surfaces
├── BYPASS   — Sam's integrated POCs (kernel blinder, emu stub, launcher wrap)
└── META     — this file, factsheet, folder-cleanup indexes, session findings
```

Root-level dossiers (30 Markdown files under
`C:\Users\researcher\Downloads\eac\`) are curated, byte-anchored, and intended
for shipping. Everything under `source_mds/` (786+ MDs) is working notes —
raw dumps, per-function disassembly, chain walks, FMix brute-force logs,
VMProtect handler catalogs. Working notes are source material; root dossiers
are the distilled product.

**Bottom line:** if you are reading to do work, start at a root dossier.
If you are verifying a claim in a root dossier down to the per-instruction
level, trace through to `source_mds/`.

---

## 1. Master pointer

`FORTNITE_EAC_COMPLETE.md` is the 1858-line master. It has 25 top-level
sections; every root dossier is either a deep-extraction of one of those
sections or a cross-cutting index. The master itself is the fast answer
when you want one.

| Master section | Focus | Lines |
|----------------|-------|-------|
| §1  (1.1–1.16) | Driver — PE, DriverEntry, IOCTLs, callbacks, minifilter, hash-dispatch, VMProtect, TLV | ~42–329 |
| §2  (2.1–2.10) | b.dll user-mode detection core — zero-IAT, SplitMix64 dispatch, 237 direct syscalls | 330–418 |
| §3  (3.1–3.6)  | a.dll preflight — VMProtect dispatcher, encrypted .data, decryptor | 419–492 |
| §4  (4.1–4.10) | Service EXE — CLI, SCM registration, named events, TPM attestation, 23 event cases | 493–625 |
| §5             | Launcher `FortniteClient-Win64-Shipping_EAC_EOS.exe` | 626–674 |
| §6             | Launcher error enum (62 keys) | 675–738 |
| §7             | 24 `AntiCheat.*` telemetry events | 739–754 |
| §8  (8.1–8.4)  | Usermode stub (`eac_usermode_*.dll`) + 8 hooked NT APIs | 755–795 |
| §9  (9.1–9.5)  | EOSSDK — Client/Server exports, Platform factory, Subject/Observer, 11-member enum | 796–917 |
| §10            | Fortnite-side integration | 918–943 |
| §11            | **IPC lifecycle — Service ↔ Driver ↔ Game Agent** (the ban-pipeline backbone) | 944–1013 |
| §12 (12.1–12.4)| Backend — telemetry endpoints, module CDN, Fortnite backend, XMPP | 1014–1189 |
| §13 (13.1–13.5)| HWID fingerprinting (anchors, markers, instruction footprint, clean-reset, Linux) | 1190–1240 |
| §14            | Private PKI — Anti-Cheat Integrity CA11 | 1241–1286 |
| §15 (15.1–15.4)| Blacklists — driver, process, vendor, pbrules.bin | 1287–1331 |
| §16 (16.1–16.13)| **Detection taxonomy** — flag families, severity, enforcement ladder, scoring | 1332–1472 |
| §17 (17.1–17.3)| Live network captures (2026-12-05 pcap) | 1473–1549 |
| §18            | Linux EAC v2 port surface | 1550–1577 |
| §19            | Dynamic capture kits under `dynamic_capture/` | 1578–1599 |
| §20 (20.1–20.3)| **Historical bypass surface** — kernel (12), user-mode (34+), fresh-reversal (2026-12-07) | 1600–1680 |
| §21 (21.1–21.4)| External research — UC threads, repos, references, researchers | 1681–1732 |
| §22            | Hd2mem parallel context | 1733–1750 |
| §23            | VMProtect totals across corpus | 1751–1766 |
| §24 (24.1–24.9)| Crypto summary — hashes, SHA sites, symmetric, asymmetric, TLS, compression, TPM, driver signing | 1767–1822 |
| §25            | Housekeeping | 1823+ |

**Reading rule:** jump to the section you need in the master. Only crack
open a root dossier when the master references you out, when you need the
byte-anchors beyond a summary table, or when you are verifying a claim.

---

## 2. Reading arcs — pick the one that matches your task

Each arc is a **path**, not a list. Walk it top-to-bottom. The order is
chosen so each dossier primes the one after it.

---

### §A — Static-RE researcher new to EAC

You have IDA/Ghidra/Binja and the binaries. You want to understand what
is in the box, how obfuscation is layered, and where the detection logic
lives before touching dynamic tooling.

**Arc targets (named in the task scope):**
`BINARY_ARCHITECTURE → OBFUSCATION_LAYERS → HASH_DISPATCH_CATALOG →
USERMODE_DETECTION_MAP → NAMED_OBJECT_DETECTIONS`

**What that maps to today:**

| Arc target | Where it lives now | Entry point |
|------------|--------------------|-------------|
| `BINARY_ARCHITECTURE`      | `FORTNITE_EAC_COMPLETE.md` §1.1–1.2, §2.1, §3.1, §4.1, §5 (component PE profiles); + `source_mds/10_architecture_overview.md`, `11_driver_load_and_init.md` | `FORTNITE_EAC_COMPLETE.md` "Component map" + §1 |
| `OBFUSCATION_LAYERS`       | `FORTNITE_EAC_COMPLETE.md` §1.9, §3.4–3.5, §23; + `source_mds/VMPROTECT_DEVIRT_COMPLETE.md`, `VMP_ARCHITECTURE_COMPLETE.md`, `VMP_HANDLER_SEMANTICS.md`, `OBF_LAYER_MAP.md`, `ADLL_VMP_HELPER_472BC_DEEP.md` | `OBF_LAYER_MAP.md` → master §23 for totals |
| `HASH_DISPATCH_CATALOG`    | `FORTNITE_EAC_COMPLETE.md` §1.8, §2.2; + `source_mds/24_murmur_fmix64_dispatch_catalog.md`, `25_splitmix64_clustering_bdll.md`, `BDLL_SPLITMIX64_*`, `DRIVER_MURMUR_FMIX_REGISTER_DISTRIBUTION.md`, `FMIX64_PREIMAGES_RECOVERED.md`; + CSV catalogs `pocs/hash_dispatch/driver_m1_sites.csv` (12,956 driver sites), `pocs/hash_dispatch/bdll_splitmix64_sites.csv` | master §1.8 → `pocs/hash_dispatch/driver_m1_per_function.csv` to pick a target |
| `USERMODE_DETECTION_MAP`   | `FORTNITE_EAC_COMPLETE.md` §2 (b.dll), §8 (stub), §16 (detection taxonomy); + `source_mds/BDLL_FUNCTIONAL_SYSCALLS_DETECTION_MAP.md`, `BDLL_CAPABILITY_MAP.md`, `EAC_USERMODE_STUB_ANALYSIS.md`, `31_usermode_hooks.md`, `32_process_environment_scans.md`, `34_overlay_and_window_detection.md`, `35_dxgi_and_gpu_surface.md` | master §16.1 flag families |
| `NAMED_OBJECT_DETECTIONS`  | `ADLL_NAMEDOBJ_INVENTORY.md` (root) — 4 encrypted probes at a.dll `0x18009bd6d..0x18009bea2`; + `source_mds/ADLL_OPENEVENT_CONSUMERS.md`, `SVC_NAMED_EVENTS.md`, `DETECTION_window_mutex_blacklist.md` | `ADLL_NAMEDOBJ_INVENTORY.md` + POC `pocs/adll_namedobj/adll_namedobj_decrypt.py` |

**Companion dossiers you will keep open:**
- `FORTNITE_EAC_COMPLETE.md` (master; always have it on a second monitor)
- `HANDBOOK_INVENTORY_FACTSHEET.md` (byte-anchor sheet; reference, do not re-derive)
- `source_mds/MASTER_INDEX.md` or `source_mds/MEGA_INDEX_V3.md` (into-the-weeds index)

**Verification pattern:** every root dossier claim has a byte-anchor
(VA, section offset, imm64, SHA-256) and a per-function working note
in `source_mds/`. If a root dossier says "driver `.rdata` contains 12
RSA SPKI blobs at `0x14260f9b8..0x142613d17`", the verification lives in
`source_mds/CRYPTO_CONSTANTS_LOCATED.md` and `RDATA_API_NAME_SCAN.md`,
and you can confirm with a hex dump at the cited VA.

---

### §B — Network / protocol researcher

You want the wire. Endpoints, pinning status, EOSSDK touchpoints, what
the service sends and when, and how the session life-cycle maps to
backend events.

**Arc targets:**
`TLS_PIN_HARNESS → SERVER_PROTOCOL → EOS_SDK_INTEGRATION →
SESSION_LIFECYCLE → EMULATION_SPEC`

**What that maps to today:**

| Arc target | Where it lives now | Entry point |
|------------|--------------------|-------------|
| `TLS_PIN_HARNESS`       | `TLS_PIN_HARNESS.md` (root) — service.exe pin confirmed dead-pin (lone caller `0x462875` passes NULL from unwritten stack slot `[ebp-0x110]`); + `source_mds/SVC_LIBCURL_PIN_ANALYSIS.md`, `BINARIES_PIN_MANIFEST.md`; + `pocs/tls_pin/pin_static_xref.py`, `pocs/tls_pin/pin_frida.js`, `pocs/tls_pin/setup_wrapper_callers.md` (Setup.exe 3-arg cdecl wrapper also dead-pin) | `TLS_PIN_HARNESS.md` §1 |
| `SERVER_PROTOCOL`       | `FORTNITE_EAC_COMPLETE.md` §11 (IPC) + §12 (backend) + §17 (live captures 2026-12-05); + `source_mds/SVC_TELEMETRY_ENDPOINTS.md`, `SVC_TELEMETRY_SENDER.md`, `DRIVER_TLV_*` (119 TLV classes, TLV wire format in `DRIVER_TLV_SCHEMA.md`), `SVC_IOCTL_RECEIVE_DECODER.md` | master §11 → `DRIVER_TLV_SCHEMA.md` → `SVC_IOCTL_RECEIVE_DECODER.md` |
| `EOS_SDK_INTEGRATION`   | `FORTNITE_EAC_COMPLETE.md` §9 + §10; + `source_mds/47_eossdk_full_export_walk.md`, `37_eos_sdk_touchpoints.md`, `EOSSDK_ANTICHEAT_INTERNALS_CRACKED.md`, `EOSSDK_ANTICHEAT_SERVER_VTABLE.md`, `FORTNITE_EOSSDK_API_COMPLETE.md`, `EOSSDK_NOTIFY_FIRE_18_TRAMPOLINES.md` | `FORTNITE_EOSSDK_API_COMPLETE.md` + master §9 |
| `SESSION_LIFECYCLE`     | `BAN_PIPELINE_WALKTHROUGH.md` (root) — 12-step end-to-end kernel-scan → ban-event trace; + `FORTNITE_EAC_COMPLETE.md` §11, §16.3 (8-tier enforcement ladder), §16.6 (delay distribution); + `source_mds/SVC_MAINLOOP_PIPELINE_SEMANTICS.md`, `LIVE_LAUNCHER_LOG_SESSION_TIMELINE.md` | `BAN_PIPELINE_WALKTHROUGH.md` cover → step 1 |
| `EMULATION_SPEC`        | `pocs/eac-emu-stub/README.md` + `eac_emu_stub.c` + `b_dll_ordinals.c` (b.dll emulator); + `pocs/eac-launcher-wrapper/eac_launcher_wrapper.c` (a.dll preflight replacement); + `pocs/eac-service-emu/eac_service_emu.c` (fake service skeleton); + `source_mds/SAM_SMART_PROTOCOL.md`, `META7_STUB_REPLACEMENT_PROBE_KIT.md`, `EAC_USERMODE_STUB_IPC_DISPATCHER.md` | `pocs/eac-emu-stub/README.md` |

**Companion dossiers you will keep open:**
- `TLS_PIN_HARNESS.md` (until you have the client cert story clean)
- `BAN_PIPELINE_WALKTHROUGH.md` (life-cycle spine)
- `EPIC_INFRA_INVENTORY.md` (if you need to understand which hostname is which plane)

**Live capture to lean on:** `C:\Users\researcher\Downloads\eac\dynamic_capture\`
holds the canonical pcap `EAC_Network_Trace.pcapng` (984 MB) + ETL +
procmon + livedump. Master §17 cites specific SNIs and counts.

---

### §C — Kernel researcher

You have WinDbg attached, HVCI off on the test VM, and you want to
understand what the driver loads, scans, and exports.

**Arc targets:**
`KERNEL_DETECTION_MAP → MEMORY_INTEGRITY → HOOK_DETECTION`

**What that maps to today:**

| Arc target | Where it lives now | Entry point |
|------------|--------------------|-------------|
| `KERNEL_DETECTION_MAP`  | `FORTNITE_EAC_COMPLETE.md` §1.5 (15 IOCTL handlers — 13 of 15 still VMP-locked), §1.6 (callbacks), §1.7 (minifilter), §16.13 (ETW-TI GUID `{F4E1897C-BB5D-5668-F1D8-040F4D8DD344}`); + `source_mds/21_ioctl_surface.md`, `27_ioctl_handlers_full_walk.md`, `12_kernel_callbacks.md`, `28_minifilter_extension_table.md`, `DRIVER_FLT_PREOP_DISPATCHER.md`, `DRIVER_DETECTION_CALLBACKS.md`, `DETECTION_ioctl_semantics.md` | master §1.5 → `IOCTL_SEMANTIC_CORROBORATION.md` |
| `MEMORY_INTEGRITY`      | `FORTNITE_EAC_COMPLETE.md` §1.14 (physical memory watch), §1.11 (timing/DSE/HVCI/hypervisor), §22 (kernel module integrity cross-ref); + `source_mds/14_memory_integrity_scans.md`, `15_dse_hvci_vbs.md`, `16_hypervisor_detection.md`, `17_patchguard_interaction.md`, `20_physical_memory_paths.md`, `22_kernel_module_integrity.md`, `HYPERVISOR_DETECTION_SURFACE.md`, `DETECTION_memory_scan_targets.md`, `DETECTION_module_sig_verify.md` | master §1.11 → `source_mds/14_memory_integrity_scans.md` |
| `HOOK_DETECTION`        | `EAC_HOOK_DETECTION.md` (root, 47 KB) — the cross-cutting hook inventory; + `FORTNITE_EAC_COMPLETE.md` §16.12 (hooking/integrity), §8 (usermode stub hooks); + `source_mds/31_usermode_hooks.md`, `DETECTION_injection_prevention.md`, `DETECTION_syscall_resolution.md`, `EAC_USERMODE_STUB_ALL_TRAMPOLINES.md` | `EAC_HOOK_DETECTION.md` |

**Byte-anchors you will rely on:**
- Driver ImageBase `0x140000000`, 46,171,808 B, SHA-256 `3EABCFE9…5C5D2B`
- VMENTER sites: 12,956 enumerated in driver (`source_mds/DRIVER_VMENTER_FULL_CATALOG.md`)
- VMP K0 constant `0xFF51AFD7ED558CCD` (1176 hit sites)
- Wintrust GUIDs baked in driver: `00AAC56B-CD44-11D0-8CC2-00C04FC295EE` (GENERIC_VERIFY_V2), `F750E6C3-38EE-11D1-85E5-00C04FC295EE` (GENERIC_CERT_VERIFY)
- 12 RSA SPKI blobs in `.rdata` at `0x14260f9b8..0x142613d17`
- 2 ECDSA-P256 keys at `0x1402eaff0`, `0x1402fec70`

**Companion POCs for this arc:**
- `pocs/eac-kernel-blinder/` — base-layer blinder (ETW-TI, Ob/Ps/Cm/Mm callback neutering)
- `pocs/eac-blinder-integrated/` — kernel blinder + user-mode response faker (DKOM hide, VAD filter, SEH scrub, NT hooks)

---

### §D — Identity / infrastructure researcher

You want to understand where Epic's backend lives, which identity planes
gate which hosts, and how EAC infra relates to Epic's broader estate.

**Arc targets:**
`EPIC_IDENTITY_PLANES → OKTA_CLIENTID_CATALOG →
EPIC_INFRA_INVENTORY → EPIC_ADJACENT_SURFACES`

**What that maps to today:**

| Arc target | Root dossier | Primary value |
|------------|--------------|---------------|
| `EPIC_IDENTITY_PLANES`   | `EPIC_IDENTITY_PLANES.md` | Identifies the four identity planes: Okta (workforce), Cloudflare Access (infra), AWS ALB OIDC on `*.ai.*` (fourth plane candidate), customer identity on `account-public-service-prod03.ol.epicgames.com` (separate consumer). Fingerprints: Okta tenant `epicgames.okta.com`, CF Access JWKS `/cdn-cgi/access/certs`, ALB OIDC callback `/oauth2/idpresponse`, MCP OAuth 2.1 on leela/collab/collabhub. |
| `OKTA_CLIENTID_CATALOG`  | `OKTA_CLIENTID_CATALOG.md`   | Confirmed Okta: Atlas `0oa1i03h1pfkdGA8y0x8`, shared Collab/Leela/CollabHub `0oa1ms0cauumYGwWm0x8` (custom AS `aus1md9jabogBkLyY0x8`). Non-Okta EAS: UE.com `b8e66790fe244b89a47f4e2c7ed77047`, dev.epicgames.com `1412c33087cc452283d371665a8e5fbc`, Fab `xyza7891REBVsEqSJRRNXmlS7EQHM459`. Portico `0oa1ncdmczgMCQtpZ0x8` is DNS-dead at the public edge. `0oa3RMCBGBxL4qOsYvlp` refuted as regex false-positive in Round 5. |
| `EPIC_INFRA_INVENTORY`   | `EPIC_INFRA_INVENTORY.md`    | Baseline 3630 unique hostnames + Round-5 CT retry delta +1266 = 4896 total. `.internal.epicgames.net` 1978 hosts (98% split-horizon). `.on.epicgames.com` 998 hosts. `.ol.epicgames.com` 110-host sibling zone (previously uncatalogued). |
| `EPIC_ADJACENT_SURFACES` | `EPIC_ADJACENT_SURFACES.md`  | Round-5 passive sweep of 40 candidates. Clusters: Cloudflare content (6; 3 Next.js), CloudFront+S3 (2), Atlassian Statuspage `status.epicgames.com`, Express+Sentry+Launchdarkly on `metahuman.*`. UEFN surfaces live under existing zones (uefn.com not registered). |

**Dossiers you will cross-reference:**
- `ARGO_SERVICE_TAXONOMY.md` — 2204 CT hosts on `*.argocd.internal.epicgames.net`; Schema A parses 348 (209 apps, 215 tenants, 14 AWS regions)
- `EPIC_AI_SURFACE.md` — 18 hosts on `*.ai.epicgames.com`, Claude Code deployment (`claude-code.{live,staging}.ai.epicgames.com`), Portkey LLM gateway, ArtOps
- `CREDENTIAL_SIBLING_FINGERPRINT.md` / `CREDENTIALDIRECTORY_FINGERPRINT.md` / `ACCREDIBLE_FAVICON_PIVOT.md` — Accredible-vendor pair (Credential Viewer + Spotlight)
- `FAB_LIVE12_AUTH_INVENTORY.md` / `FAB_WS_CORS_PROBE.md` / `FAB_DNS_DEAD_REPORT.md` — Fab marketplace
- `CT_RETRY_DELTA.md` — passive multi-source CT re-sweep; where the +1266 delta comes from
- `ULP_WORKFORCE_AUDIT.md` — ULP corpus grep against `epicgames.okta.com` (1 confirmed `@epicgames.com` credential surfaced)
- `ACTUATOR_REVERIFY_ADDENDUM.md` — retracts the fastwins "9 Spring hosts leak `/actuator/*`" claim (all were 30x redirects into Okta/CF-Access login HTML)

**Session-findings backbone for this arc:** read in order
`SESSION_FINDINGS_2026-12-07.md` → `_ROUND3.md` → `_ROUND4.md` → `_ROUND5.md`.
Round 5 is the current state; Rounds 1–4 are how we got there.

---

### §E — Full-stack reader

You want the whole picture. One scan from kernel detection to user-visible
error, with network and backend in between.

**Walk:**

1. **This file** (`EAC_RESEARCH_ARC.md`) — the shape.
2. `BAN_PIPELINE_WALKTHROUGH.md` — the 12-step spine. Every transition is
   labelled `[byte]/[emu]/[dyn]/[inf]/[ext]` so you see exactly where
   verification is and where it isn't.
3. User-mode detection map via §A (`FORTNITE_EAC_COMPLETE.md` §2 + §16
   detection taxonomy) — now you know what each step scans for.
4. `EAC_BYPASS_SURFACE_ANALYSIS.md` — current research posture. What has
   been reversed, what has been emulated, what is still VMP-locked, and
   what the open frontier looks like.
5. Dip into any arc §A–§D for the piece that matters most to your task.

The full-stack reader should expect to spend an afternoon on steps 1–3
and the rest of a week on step 4. Step 5 is weeks-to-months.

---

## 3. Open questions by research arc

Not "things we did not find." **Questions a fresh sub-agent could push
materially forward in a single session.**

### §A Open (static RE)

- **Driver IOCTL semantics beyond 2 of 15.** 13 of 15 IOCTL handlers are
  still VMP-locked at the semantic level. Master §1.5 and
  `source_mds/27_ioctl_handlers_full_walk.md` have the raw handler
  carvings. Best path: NoVmp / devirt via `tools/NoVmp/` against the
  specific handlers, then diff against `DETECTION_ioctl_semantics.md`.
- **237 b.dll syscall SSN → `Nt*` name mapping.** Static resolution is
  done (`BDLL_SYSCALL_HASH_SOLVED.md`); the open question is the final
  kernel-side trap that proves each SSN against the live OS build.
  Suggested approach: WinDbg scripting against the installed service to
  capture the SSN-to-NT-name resolution at load time.
- **`ErrRpt_*` registry writer VA.** 25 values under
  `HKLM\Software\EasyAntiCheat_EOS` are known (master §4.5), writer VA
  unknown. Grep `source_mds/SVC_ERROR_REPORT_STATE.md` +
  `ERRRPT_WRITER_SURFACE.md` for the current state.
- **`AttestationKey` writer VA.** Same shape as above —
  `source_mds/SVC_TPM_ATTESTATION_FN_DISASM.md` has the TPM call sites,
  the writer VA is the remaining gap.
- **adll named-object r11 seed.** `ADLL_NAMEDOBJ_INVENTORY.md` has the
  Unicorn decoder working to the multiplicative-hash shape; the r11
  seed load at `0x18009b98b` (`mov r11, [rbp-0x58]`) resists static
  recovery. All four constant guesses failed. Best path: Frida against
  the live load, which `pocs/adll_namedobj/adll_namedobj_frida.js`
  already scaffolds.

### §B Open (network / protocol)

- **DeviceIoControl → service receive causal join.** `BAN_PIPELINE_WALKTHROUGH.md`
  marks this as unrecovered (absent from service IAT and strings). The
  shared memory + named-event handshake in master §4.6 is suspected
  but not byte-anchored to the receive path.
- **1,730 of 2,493 detection VAs still unbound to an `AntiCheat.*`
  event.** Master §7 has the 24 telemetry events and
  `source_mds/DETECTION_trigger_to_event_xref.md` has the current
  binding. 76% of VAs are still floating. Best path: dynamic capture
  via `dynamic_capture/G006_capture_etw.ps1` with live playback and
  cross-reference against `AntiCheat.*` event names.
- **b.dll worker pinning.** Zero `sha256//` strings in b.dll was the
  pass-5 finding (`SVC_LIBCURL_PIN_ANALYSIS.md`); mitmproxy already
  captured worker flows via WinHTTP/WinINET. Confirmed-with-shape says
  no in-binary pin but the WinHTTP certificate validation surface has
  not been fully walked.
- **Client cert chain story.** `embedded_launcher_cert.der` and
  `epic_games_cert.der` at folder root are known (shared with master
  §14). The handshake-level use of these in the service EXE is covered
  by `LIVE_CERT_CHAIN_FULL.md`; the exact code path that binds them to
  the outbound curl handle is still open.

### §C Open (kernel)

- **Minifilter denial semantics at scale.** Master §1.7 and
  `source_mds/DRIVER_FLT_DENY_PATH_PROBE.md` have the path probe;
  the full predicate tree over the 73 handler-exit classes
  (`source_mds/FULL_73_HANDLER_EXIT_CLASSES.md`) is not yet unified.
- **HVCI/VBS observable-vs-actual.** `source_mds/G027_HVCI_VBS_SECUREBOOT_AB_DOSSIER.md`
  has the A/B-test capture recipe. Running it on a modern Windows 11
  24H2 build is the open experiment.
- **PatchGuard coexistence.** Master §1.12 and
  `source_mds/17_patchguard_interaction.md` describe the surface; the
  specific PG probe vectors EAC writes are still inferred, not
  byte-anchored to a timer-callback install site.

### §D Open (identity / infra)

- **1856 of 2204 Argo hosts don't fit Schema A.** Schema B/C/D parsing
  is open (`ARGO_SERVICE_TAXONOMY.md` §3). Codename→function mapping is
  inferred.
- **648 `.internal.*` hosts unparsed after Schema A+B.**
  `SESSION_FINDINGS_2026-12-07.md` tracks the gap.
- **Custom AS `aus1md9jabogBkLyY0x8` `.well-known/openid-configuration`
  not fetched.** `OKTA_CLIENTID_CATALOG.md` has the tenant string; the
  AS-level config is still missing.
- **Portico Okta app** likely still provisioned despite DNS-dead public
  edge. No way to verify without inside access.
- **`support.fab.com` dangling CNAME takeover candidate.** TLS/TCP fails
  on every path; `FAB_LIVE12_AUTH_INVENTORY.md` flags but does not
  test for takeover.
- **CF Access JWKS at `/cdn-cgi/access/certs`** not successfully fetched
  for `epicgamesinc.cloudflareaccess.com`.
- **MCP `/mcp/oauth/register` anonymous-registration gate** — passive-only
  verification (`SESSION_FINDINGS_2026-12-07_ROUND3.md` §D). Actual
  registration attempt not performed.

### §E Open (full-stack)

- Rebuild the ban pipeline with a working proxy against a live sandbox
  deployment ID and verify each of the 12 steps against observed traffic.
- Replace the stub (`pocs/eac-emu-stub/`) progressively — `b_dll_ordinals.c`
  currently exports a `.def` that resolves. Make each ordinal actually
  do the right thing, one at a time.

---

## 4. Known gaps that fresh research would fill

These are the gaps most likely to move the needle. Ranked by impact.

1. **Live kernel SSN capture.** Resolves the 237 b.dll syscall mapping
   and most of the 13-of-15 IOCTL semantic gap in one pass. Tool:
   WinDbg + `dynamic_capture/G005_generate_windbg_script.py` + a
   non-production host.
2. **VMProtect devirtualization at scale.** `tools/NoVmp/` is present;
   the question is whether the current build handles the EAC K0
   `0xFF51AFD7ED558CCD` dispatcher cleanly. If yes, 95% of the
   remaining semantic gaps collapse. If no, Souper-based relifting
   per the `source_mds/VMPROTECT_DEVIRT_COMPLETE.md` plan.
3. **Dynamic detection-trigger → AntiCheat.* event binding.** Bind
   the 1,730 floating VAs. Tool:
   `dynamic_capture/G006_capture_etw.ps1` with a live play-session,
   correlated against `source_mds/DETECTION_trigger_to_event_xref.md`.
4. **DeviceIoControl → service receive bridge.** Root-cause the IPC
   gap in `BAN_PIPELINE_WALKTHROUGH.md`. Tool:
   `tools/ioctl_logger/` + `dynamic_capture/G005_*` + ProcMon on the
   `\\.\EasyAntiCheat_EOS` device + service shared-memory monitoring.
5. **Full-body WinHTTP worker request capture under mitmproxy with
   the EAC CA chain patched in.** Would give byte-anchored request
   bodies for backend endpoints beyond what master §17 pcap decrypt
   recovered.
6. **Fresh CT sweep against the Round-5 baseline.** 1266 host delta
   in one session is a lot. Run `recon/pass5/` passive sweep tooling
   again in a week and see what new certs show up.
7. **Fab dangling-CNAME probe set.** 17 NXDOMAIN hosts across 4
   resolvers (`FAB_DNS_DEAD_REPORT.md`); takeover status not tested.
8. **a.dll runtime seed probe via Frida.** `pocs/adll_namedobj/adll_namedobj_frida.js`
   is scaffolded. Live attach gives the r11 seed inside one hook.

---

## 5. Tool inventory — Frida harnesses, Python RE scripts, probe scripts

**Absolute paths only.** Everything is Windows; forward slashes used
because this is Git Bash territory.

### 5.1 Frida harnesses

| Path | Target | Purpose |
|------|--------|---------|
| `C:/Users/researcher/Downloads/eac/pocs/adll_namedobj/adll_namedobj_frida.js` | `a.dll` loaded in service process | Capture r11 seed + decrypted named-object literals at the 4 probe sites `0x18009bd6d..0x18009bea2` |
| `C:/Users/researcher/Downloads/eac/pocs/tls_pin/pin_frida.js` | `EasyAntiCheat_EOS.exe` (service) | Confirm/deny pin fire at `Curl_pin_peer_pubkey` entry `0x441c00`; log the lone caller `0x462875` argument state |

### 5.2 Python RE scripts

| Path | Purpose |
|------|---------|
| `C:/Users/researcher/Downloads/eac/pocs/adll_namedobj/adll_namedobj_decrypt.py` | Unicorn-based decoder for the 4 encrypted named-object probes; multiplicative-hash recovery of persistent r11 seed * 11 imm64 constants |
| `C:/Users/researcher/Downloads/eac/pocs/tls_pin/pin_static_xref.py` | Static xref enumerator for `Curl_pin_peer_pubkey` in the service EXE; emits `pin_static_xref.json` |
| `C:/Users/researcher/Downloads/eac/pocs/tls_pin/setup_wrapper_callers.py` | Setup.exe 3-arg cdecl wrapper caller enumeration; proves Setup.exe pin is also dead code |
| `C:/Users/researcher/Downloads/eac/scripts/k3_integrity_audit.py` | K3 opcode / integrity-audit cross-check against VMP dispatcher tables |
| `C:/Users/researcher/Downloads/eac/scripts/opsec_redact.py` | Opsec redactor used before publishing any dossier |
| `C:/Users/researcher/Downloads/eac/tools/direct_dump_adll.py` | Direct process-memory dump of `a.dll` runtime image (produces `tools/dumps/adll_loaded_v2.dmp`) |
| `C:/Users/researcher/Downloads/eac/tools/load_and_dump_adll.py` | Load + dump pipeline for `a.dll` — alternative to `direct_dump_adll.py` |
| `C:/Users/researcher/Downloads/eac/tools/carve_pe_images.py` | PE-image carver across livedump / minidump artifacts |
| `C:/Users/researcher/Downloads/eac/tools/probe_adll_natural_consumers.py` | Enumerate "natural" consumers of a.dll exports — functions that call each export in the wild |
| `C:/Users/researcher/Downloads/eac/tools/probe_adll_b2_targeted.py` | Targeted probe of the a.dll `b2` export (preflight entry) |
| `C:/Users/researcher/Downloads/eac/tools/resolve_adll_d_call.py` | Resolve the a.dll `d`-body call boundary |

### 5.3 Dynamic capture kits

All under `C:/Users/researcher/Downloads/eac/dynamic_capture/`. Each kit has
a `README.md`, a `.bat` + `.ps1` launcher, and a `*_postprocess.py`.

| Kit | Purpose |
|-----|---------|
| `G002_*` | Fresh a.dll runtime dump + diff against the on-disk packed image |
| `G005_*` | Dynamic IOCTL capture at the `\\.\EasyAntiCheat_EOS` device boundary |
| `G006_*` | ETW capture across the service + launcher + driver with handler breakpoints |
| `G017_*` | Service launch + initial state capture |

### 5.4 Bypass / emulation POCs (Sam-authored, not EAC)

Under `C:/Users/researcher/Downloads/eac/pocs/`.

| POC dir | Target role |
|---------|-------------|
| `eac-blinder-integrated/` | Full-stack kernel-blinder driver + user-mode `response_faker.c` + DKOM hide / Ob callbacks / VAD filter / NT hook scrub / forensic scrub. Two build variants: `rage_drv.sys` (standard) + `rage_drv_NULL.sys` (null-entry). |
| `eac-kernel-blinder/` | Base-layer kernel blinder (ETW-TI mute + Ob/Ps/Cm/Mm callback neutering) — the kernel-only predecessor to `-integrated` |
| `eac-emu-stub/` | b.dll emulator — `b_dll_ordinals.c`/`.def` export shim + `eac_emu_stub.c` main shim. Replaces b.dll at service load time with a stub that answers ordinals. |
| `eac-launcher-wrapper/` | a.dll preflight replacement — `eac_launcher_wrapper.c`/`.def`. Wraps a.dll's preflight so the service never sees the real preflight-fail signal. |
| `eac-service-emu/` | Fake service skeleton — stands up a named-pipe / shared-memory server that answers the game-side agent's handshake without a real service EXE. |

### 5.5 External / vendored tooling

| Path | Role |
|------|------|
| `C:/Users/researcher/Downloads/eac/tools/NoVmp/` + `NoVmp-master/` | VMProtect devirtualizer |
| `C:/Users/researcher/Downloads/eac/tools/ghidra_12.2_PUBLIC/` | Primary static-RE workbench |
| `C:/Users/researcher/Downloads/eac/tools/hyperdbg/` | Hypervisor-based debugger — used when WinDbg trips driver-side anti-debug |
| `C:/Users/researcher/Downloads/eac/tools/memprocfs/` | Live memory as a filesystem — handy for runtime module inspection without attaching a debugger |
| `C:/Users/researcher/Downloads/eac/tools/pe-sieve64.exe` | Injected-code finder — used against the service process to cross-check hook detection claims |
| `C:/Users/researcher/Downloads/eac/tools/hollows_hunter64.exe` | Pair with pe-sieve for process-level hollowing checks |
| `C:/Users/researcher/Downloads/eac/tools/capa_out/` + `capa-rules-master/` + `capa-sigs/` | capa output + rule tree for capability-level fingerprinting |
| `C:/Users/researcher/Downloads/eac/tools/mal_unpack/` | Unpacker used to produce `b.dll` from the packed shipping image |
| `C:/Users/researcher/Downloads/eac/tools/livekd/` | Sysinternals LiveKD — the source of `EAC_LiveDump.dmp` |
| `C:/Users/researcher/Downloads/eac/tools/procmon/` | ProcMon capture directory |
| `C:/Users/researcher/Downloads/eac/tools/minhook-master/` | MinHook source — the hook library used in POC trampolines |
| `C:/Users/researcher/Downloads/eac/tools/etl2pcapng.exe` | ETL → pcapng converter for `EAC_Runtime_Trace.etl` |
| `C:/Users/researcher/Downloads/eac/tools/ioctl_logger/` | Custom IOCTL logger built for the `\\.\EasyAntiCheat_EOS` device |
| `C:/Users/researcher/Downloads/eac/tools/adll_d_breakpoint.cpp` + `.exe` | Breakpoint probe for the a.dll `d`-body body boundary (companion to `resolve_adll_d_call.py`) |
| `C:/Users/researcher/Downloads/eac/tools/winpmem_x64.sys` | Physical memory acquisition — not EAC-related, present for live-forensic capture |

### 5.6 Recon tooling

Under `C:/Users/researcher/Downloads/eac/recon/`.

| Path | Purpose |
|------|---------|
| `recon/probe.sh` | Baseline HTTP probe |
| `recon/probe_one.sh` | Single-host probe variant |
| `recon/probe_matrix.tsv` + `probe_matrix2.tsv` | Probe matrices (host × path × expected shape) |
| `recon/mitm/` | mitmproxy artifacts |
| `recon/okta/` | Okta-specific probe outputs |
| `recon/pass4/` + `recon/pass5/` | Pass-N recon output trees |
| `recon/everything/` | Union artifact tree across passes |
| `recon/talon_js/` | JS-based content capture helpers |
| `recon/PASS[2-5]_FINDINGS.md` + `MASTER_DOC.md` + `EPIC_EAC_RECON_REPORT.md` | Pass summaries |

### 5.7 Canonical traces

| Path | Size | Role |
|------|------|------|
| `C:/Users/researcher/Downloads/eac/traces/` or ETL at root | 3.6 GB | `EAC_Runtime_Trace.etl` — ETW across launcher + service + driver |
| `C:/Users/researcher/Downloads/eac/` (livedump) | 2.2 GB | `EAC_LiveDump.dmp` — kernel-mode live memory |
| `C:/Users/researcher/Downloads/eac/dynamic_capture/` or tools/procmon/ | 1.4 GB | `EAC_ProcMon.pml` |
| `C:/Users/researcher/Downloads/eac/` or recon/ | 984 MB | `EAC_Network_Trace.pcapng` — the pass-5 live capture referenced in master §17 |
| `C:/Users/researcher/Downloads/eac/tools/dumps/adll_loaded_v2.dmp` | 82 MB | Runtime a.dll image dump — the source for the ADLL_* dossier family |

---

## 6. How to extend — adding to this handbook

### 6.1 Where things live

| Kind of document | Directory | Example |
|------------------|-----------|---------|
| Root dossier (shipping, byte-anchored, 5-section contract) | `C:/Users/researcher/Downloads/eac/*.md` | `TLS_PIN_HARNESS.md`, `ADLL_NAMEDOBJ_INVENTORY.md`, `BAN_PIPELINE_WALKTHROUGH.md` |
| Working note (per-function disassembly, chain walk, FMix brute-force log) | `source_mds/*.md` | `BDLL_SYSCALL_HASH_SOLVED.md`, `VMP_HANDLER_SEMANTICS.md`, `DRIVER_TLV_SCHEMA.md` |
| Session findings (consolidated end-of-session) | Root `SESSION_FINDINGS_*.md` | `SESSION_FINDINGS_2026-12-07_ROUND5.md` |
| POC source | `pocs/<name>/` | `pocs/eac-emu-stub/` |
| Tool script | `tools/` or `scripts/` or `pocs/<name>/` | `scripts/k3_integrity_audit.py`, `pocs/tls_pin/pin_frida.js` |
| Capture kit | `dynamic_capture/G###_*` | `G005_*` IOCTL capture |
| Recon pass | `recon/pass#/` + `recon/PASS#_FINDINGS.md` | `recon/pass5/` |
| Factsheet (single source of truth for byte-anchors) | Root `HANDBOOK_INVENTORY_FACTSHEET.md` | the one that exists |
| This file | Root `EAC_RESEARCH_ARC.md` | the one you are reading |

### 6.2 House style for root dossiers

Every root dossier follows:

1. **Header block.** Status (`final` / `draft` / `addendum` / `retracted`),
   date (ISO), scope (one sentence), target binary / endpoint / host
   (with exact path + SHA-256 where applicable).
2. **Byte-anchored claims only.** Every factual statement is pinned to
   one of: a file byte offset, a virtual address, a PE section, an
   imm64 constant, a SHA-256, a URL, or a specific line in a specific
   source_mds/ working note. Statements that are *inferred* get an
   explicit `[inf]` tag. Statements that are *extrapolated from a byte
   anchor to a semantic* get `[byte→inf]`.
3. **5-section contract** (the master uses variants of this):
   - §1 Overview / scope / target
   - §2 Internals / mechanism / wire-format
   - §3 Detection vectors (what this surface detects, how it reports)
   - §4 Known bypass surface (what has been tried, what works, what
     resists)
   - §5 References / source_mds/ cross-refs / external
4. **No hedging language in root dossiers.** If a claim is uncertain,
   say so with an explicit tag (`[inf]`, `[guess]`, `[refuted]`), not
   with "possibly" / "perhaps" / "might be". Working notes in
   `source_mds/` can hedge; shipping root dossiers do not.
5. **Verifier reproducibility.** Every root dossier must be reproducible
   from the binaries at root (`EasyAntiCheat_EOS.sys`, `EasyAntiCheat_EOS.dll`,
   `EasyAntiCheat_EOS.exe`, `EasyAntiCheat.packed (1).dll`,
   `FortniteClient-Win64-Shipping_EAC_EOS.exe`, `EOSSDK-Win64-Shipping.dll`,
   `eac_usermode_stub.dll`) plus one or more trace files, with the
   specific tool-and-command cited inline. If a reader can't reproduce
   a claim, the claim is not shippable.

### 6.3 Tier tags for claims (what shows up in dossiers)

The handbook uses five transition tags in dossier bodies:

| Tag | Meaning |
|-----|---------|
| `[byte]`      | Byte-anchored — pointer to VA / file offset / SHA / imm64 in the binary |
| `[emu]`       | Emulated — proven by Unicorn / angr / symbolic execution against the binary |
| `[dyn]`       | Dynamic — observed in a trace (ETL / pcap / ProcMon / livedump / live Frida) |
| `[inf]`       | Inferred — deduced from byte-anchored evidence but not itself byte-anchored |
| `[ext]`       | External — pulled from UnknownCheats, public research, Epic docs, EOS SDK docs |

A transition in the BAN_PIPELINE_WALKTHROUGH or any root dossier should
*always* carry one of these tags. When a transition carries `[inf]` or
`[ext]`, the dossier should note what evidence would promote it to
`[byte]` or `[dyn]`.

### 6.4 Adding a new root dossier

Checklist:

1. Does this belong at the root or in `source_mds/`? Root = distilled,
   shipping, cross-referenced. `source_mds/` = working notes. If this
   is per-function disassembly, FMix brute-force, VMProtect chain
   walks, or raw strings — it goes in `source_mds/`.
2. Does it duplicate a section of `FORTNITE_EAC_COMPLETE.md`? If yes,
   either update the master and skip the root dossier, or make the new
   dossier a deeper extraction that the master references out to.
3. Does it cite byte-anchors? If not, do the work to get them. The one
   non-byte-anchored claim promoted anyway is the regression that
   breaks the next reader.
4. Does it have a clear reader arc? Which of §A–§E does it serve? If
   none, either reshape until it serves one, or reshape the arc list
   above to include it.
5. Add it to this file's reading order (§2). Add it to the
   factsheet's dossier roll-up if it introduces new byte-anchored
   facts. Update the Status column if you touch something that was
   `final`.

### 6.5 Adding a new POC

Checklist:

1. POC goes under `pocs/<descriptive-name>/`.
2. POC must include a `README.md` that states: what it does, what it
   does **not** do, what binary / endpoint / host it targets, what the
   verification signal is, and any warnings (unsigned driver, HVCI-off
   requirement, test-VM only, etc.).
3. POC source must compile. `build.bat` at the POC root is the
   convention.
4. POC artifacts (built `.sys`/`.dll`/`.exe`) live next to the source.
   Keep them in the POC dir, not at the repo root.
5. Cross-link from the relevant root dossier's §4 (Known bypass
   surface) and add the POC path to §5.4 of this file.

### 6.6 Updating session findings

Each research session ends with a `SESSION_FINDINGS_<date>[_ROUND#].md`
at the root. These are the chronological spine — they record what was
done in what order, what byte-anchors were added, what was promoted or
retracted. When a session finding resolves an open question in §3 of
this file, delete the resolved question (or mark `[resolved — see
SESSION_FINDINGS_<date>#N]`) rather than letting the question list
decay.

### 6.7 Corrections and retractions

If a root dossier makes a claim that later evidence refutes:

1. Do **not** silently edit the claim. Add an addendum
   (`*_ADDENDUM.md` at root, e.g. `ACTUATOR_REVERIFY_ADDENDUM.md`)
   that identifies the claim, the refuting evidence, and the new
   verdict.
2. Update the original dossier to carry a `Status: addendum` line in
   its header and link out to the addendum.
3. Update `HANDBOOK_INVENTORY_FACTSHEET.md` to drop or correct the
   byte-anchor that no longer holds.
4. Record the retraction in the relevant session findings file.

---

## 7. Closing orientation

- If you know exactly what you want, jump straight to the root dossier
  in §2 that owns it.
- If you want to understand the whole shape first, walk arc §E.
- If a claim surprises you, trace it: root dossier → source_mds/
  working note → byte-anchor in the binary → verify.
- If you are adding to the handbook, follow §6.
- If a byte-anchor in a root dossier does not reproduce,
  `HANDBOOK_INVENTORY_FACTSHEET.md` is the single source of truth for
  what the intended anchor was. If the factsheet also disagrees with
  the binary, the finding is refuted and needs a §6.7 correction.

The master file (`FORTNITE_EAC_COMPLETE.md`) is the first thing to
have open. This file is the second. Everything else is referenced from
one of those two.
