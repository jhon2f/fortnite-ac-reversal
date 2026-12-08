# EAC Handbook — Honest Gaps Index

**Status:** final · 2026-12-07
**Scope:** The explicit index of what we *don't* know across the entire
handbook, deduplicated across every dossier's "Honest Gaps" / "Known
Limitations" / "Still Open" section, then ranked by RESEARCH VALUE ×
EASE. This is the research TODO list — the single sheet a new sub-agent
can open to pick the next move.

**Companions:**
- `EAC_RESEARCH_ARC.md` §3 — open questions by arc
- `EAC_HANDBOOK_MASTER_INDEX.md` §5 — tiered research questions
- `NEXT_DOCS.md` §"Open gaps NOT addressed" — the six-doc remainder
- `HANDBOOK_INVENTORY_FACTSHEET.md` §6 — 20 standing byte-anchor gaps
- `BAN_PIPELINE_WALKTHROUGH.md` §10 — the 19 ban-pipeline provenance gaps

Every entry below cites the dossier it came from. Nothing invented.

---

## §0 Scoring axes

**VALUE** — how much a closure unlocks downstream:

- `CRITICAL` — collapses multiple dossiers at once (e.g. unlocks a whole
  surface, resolves thousands of floating VAs, converts [inf] shelves to
  [byte])
- `HIGH` — closes one dossier cleanly to [byte]; promotes a chain of
  dependents
- `MEDIUM` — closes one subsection; enables the next step of a chain
- `LOW` — reference / completeness; no chain promotion

**EASE** — what it takes to run:

- `E1` passive — public HTTP/CT/DNS/WHOIS; no auth, no audit log
- `E2` static re-scan — pefile / Capstone / Unicorn against on-disk bytes
- `A1` active — rate-managed probing of a live endpoint, no credentials
- `A2` live attach — Frida/WinDbg against a running Fortnite/EAC on a VM
  (1–4 hr once binary is attached)
- `A3` kernel-mode — WinDbg on a non-production host, kernel symbol server
- `D1` devirt — NoVmp / Souper against VMP blobs; weeks of tooling work
- `X1` written auth — active probe that would hit Epic's audit log
- `X2` backend-only — Epic-side ML/correlation; unobtainable from client
- `X3` hardware — TPM, HSM, physical root of trust

---

## §1 Priority matrix (TL;DR)

| Cell | Gaps |
|---|---|
| **CRITICAL × E1/E2** (ship first) | #1 `/api/v2/*.json` Statuspage harvest · #2 `.ol.epicgames.com` enumeration · #3 crt.sh `%.eac-cdn.com` + credential retry · #4 Base64-decode pass-5 Auth header |
| **CRITICAL × A1/A2** (medium-term, scripts exist) | #5 adll r11 seed Frida · #6 TLS pin-dead live MITM pcap of EAC-EOS traffic · #7 Hash-dispatch runtime log (Frida) — 100% API resolution · #8 Live kernel SSN capture (237 bdll syscalls) |
| **CRITICAL × D1** (long-horizon) | #9 VMProtect devirt at scale (K0 `0xFF51AFD7ED558CCD`) · #10 13-of-15 IOCTL semantics · #11 42 MiB VMP blob at `0x14038d000` |
| **HIGH × E1/E2** (opportunistic) | #12 Schema B parser for 1856/2204 Argo hosts · #13 648 `.internal.*` Schema C/D · #14 Setup.exe indirect-call re-walk · #15 CF Access JWKS retry · #16 Fab dangling-CNAME probe set · #17 Round-3 regex false-positive re-anchor · #18 MetaHuman Creator SaaS key extraction · #19 `credentialdirectory` favicon mmh3 proper hash |
| **HIGH × A1/A2** | #20 Frida for 4 adll named-object probe names · #21 `pin_frida.js` redundancy check · #22 ETW on `AntiCheat.*` event binding (1,730 floating VAs) · #23 DeviceIoControl → svc receive bridge (ProcMon + shared-mem) · #24 Session-key `ProtectMessage` Frida hook · #25 Caldera RACP body capture · #26 HVCI/VBS A/B on Win11 24H2 · #27 Minifilter denial semantics scale-up |
| **HIGH × X1** (requires written auth) | #28 MCP `/mcp/oauth/register` anonymous-registration test · #29 Portico Okta app internal verification · #30 `support.fab.com` subdomain-takeover check · #31 Twingate connector topology map · #32 ULP corpus full sweep (720 GB) |
| **HIGH × X2/X3** (unobtainable) | #33 pbrules.bin AES-GCM key (may be TPM-wrapped) · #34 Backend correlation ML · #35 BackendViolation (7) wire shape · #36 Signing keys (HSM) |
| **MEDIUM × E1/E2** | #37 Acquired-product-domain CT sweep (Twinmotion/Quixel/etc.) · #38 Censys/Shodan Spotlight beacon dork · #39 CORS reflection on www.fab.com · #40 EOS SDK 3.6a vs 3.6b export delta (3 names) · #41 WinTrust GUID byte-anchors in driver · #42 `MmBigPoolTable` resolution pattern · #43 scan-worker state-block struct layout · #44 `Iuebesks` token resolution · #45 Per-site C_site constant catalog (1176 fmix64 sites) |
| **MEDIUM × A1/A2** | #46 PatchGuard coexistence byte-anchor · #47 Named-pipe frame magic / opcode numeric values · #48 Server→client ban-enforcement message path · #49 DataRouter heartbeat cadence awk-pass · #50 `curl_easy_setopt` hook (base.cer role) · #51 CORS probe scope widen · #52 Launcher-only direct IOCTLs · #53 b.dll → svc shared-memory layout · #54 svc main-loop cadence |
| **MEDIUM × X1** | #55 crt.sh `%.on.epicgames.com` re-probe via Censys fallback · #56 Censys cert-history for Round-4 §2.1 three serials · #57 Deeper per-host coverage on auth-plane sweep |
| **LOW × E1/E2** | #58 CodeView GUID a.dll/b.dll `01`-age investigation · #59 Driver stripped-section-name semantics · #60 Setup.exe `GuardFlags=0x10017500` bit 0x10000 meaning · #61 `embedded_launcher_cert.der` openssl parse · #62 Topology-split counterexample watch · #63 `p4-swarm.epicgames.net` quiet-resolver follow-up |
| **LOW × A1** | #64 Response-header fingerprint per host · #65 HTTP/2 vs HTTP/1.1 ceiling · #66 TLS cipher downgrade probe (emulator distinguisher) · #67 Timing fingerprint correlation |
| **LOW × X2** | #68 `gpumgrGetGpu` kernel probe community claim · #69 PCI RedHat/QEMU device blocklist specifics · #70 ViolationType sub-enum names |

---

## §2 Priority matrix — detailed entries

### Tier A — **CRITICAL × EASY** (ship this week)

Each of these collapses a dossier chain and needs nothing more than a
passive probe, a re-scan of on-disk bytes, or a base64 decode.

---

#### Gap #1 · Statuspage `/api/v2/*.json` harvest — `status.epicgames.com`

- **Origin:** `SESSION_FINDINGS_2026-12-07_ROUND5.md` §4, bullet 2
- **Unknown:** Epic's public service catalog + incident history.
  `summary.json`, `incidents.json`, `components.json`, `history.rss`,
  `history.atom` never pulled this round.
- **Why it matters:** Vendor-standard unauthenticated JSON. Enumerates
  the Epic SRE team's own service labels and post-mortem text. Strong
  OSINT pivot for naming the Argo apps in `ARGO_SERVICE_TAXONOMY.md` §2
  back to human-readable service owners.
- **To close:** 5 unauthenticated GETs against `status.epicgames.com` +
  JSON parse.
- **Time (unblocked):** 15 min including write-up.

---

#### Gap #2 · `.ol.epicgames.com` full external-reachability enumeration

- **Origin:** `SESSION_FINDINGS_2026-12-07_ROUND5.md` §4, bullet 1;
  `EAC_HANDBOOK_MASTER_INDEX.md` §6.2 corrections row 2
- **Unknown:** 110 NEW CT-registered sibling-zone hosts (installer
  sub-plane, `aecbc` cluster, `fortnite-pub-svc` fleet) — only apex
  NXDOMAIN and sampled sub-NXDOMAIN confirmed. Split-horizon hypothesis
  working but unmeasured across the full 110.
- **Why it matters:** Sibling zone to `.on.epicgames.com` and potentially
  the Fortnite-specific backend plane (`caldera-service-prod.ol.epicgames.com`
  already lives here — `ARGO_SERVICE_TAXONOMY.md` §6). Finding any
  public break-out gives a second zone for host-plane inventory and
  possibly a second EAC endpoint cluster.
- **To close:** A/AAAA + TLS probe × 110 hosts × 4 resolvers.
- **Time:** 30–45 min with the existing `FAB_DNS_DEAD_REPORT.md`-style
  harness.

---

#### Gap #3 · `%.eac-cdn.com` + `%.credential.unrealengine.com` crt.sh retry

- **Origin:** `SESSION_FINDINGS_2026-12-07_ROUND5.md` §4, bullet 4;
  `SESSION_FINDINGS_2026-12-07_ROUND4.md` §4, bullets 2–3
- **Unknown:** Only `download.eac-cdn.com` surfaced in Round-2. Dedicated
  `%.eac-cdn.com` crt.sh sweep never done; `%.credential.unrealengine.com`
  hit 404/502 upstream.
- **Why it matters:** `eac-cdn.com` is the EAC module/driver CDN TLD;
  a full CT enumeration maps the full CDN fleet for correlation with
  `source_mds/50_eac_module_cdn_and_onwire_format.md`. Credential
  sub-FQDN count outstanding from Round-3/4.
- **To close:** Two crt.sh JSON queries in a quiet window + fallback
  to Censys / `ct.googleapis.com` / Facebook CT if 502 persists.
- **Time:** 10 min each.

---

#### Gap #4 · Base64-decode pass-5 `Authorization: Basic` header

- **Origin:** `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 3 row 12;
  `EAC_SERVER_PROTOCOL.md` §10 row 4
- **Unknown:** The service's **EOS identity tuple** — `ProductId` /
  `SandboxId` / `DeploymentId` / `ClientId` for the AntiCheatExt service
  account. The base64 blob is in the pass-5 capture.
- **Why it matters:** Promotes `EAC_SERVER_PROTOCOL.md` claim about the
  OAuth identity from [inf] to [byte]. This is the specific follow-up
  the Tier-3 rework log calls out for the re-verified dossier.
- **To close:** `echo <blob> | base64 -d`.
- **Time:** 2 minutes.

---

### Tier B — **CRITICAL × A1/A2** (medium-term, scripted and waiting)

Frida/WinDbg scripts already scaffolded in `pocs/` and `dynamic_capture/`.
Blocked only on a VM with Fortnite installed + attach permission.

---

#### Gap #5 · adll `r11` seed via Frida (the headline passive-ready item)

- **Origin:** `ADLL_NAMEDOBJ_INVENTORY.md` §9 bullet 1; `EAC_RESEARCH_ARC.md`
  §A bullet 5; `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 2 row 6;
  `EAC_USERMODE_DETECTION_MAP.md` §M row 1; `EAC_OBFUSCATION_LAYERS.md`
  gap 6; `NEXT_DOCS.md` "Open gaps NOT addressed" bullet 5;
  `BAN_PIPELINE_WALKTHROUGH.md` §10 row 13
- **Unknown:** The persistent `r11` seed loaded at `0x18009b98b`
  (`mov r11, [rbp-0x58]`). Three constant guesses tried, all failed.
  Unicorn decoder works to the `imm64 − imul(rbx, K)` multiplicative-hash
  shape; without `r11` the 4 plaintext probe names stay `[emu]` only.
- **Why it matters:** Resolves the last open piece of
  `ADLL_NAMEDOBJ_INVENTORY.md`, promotes 4 cheat-fingerprint named-object
  probes to [byte], and closes gap #13 of `BAN_PIPELINE_WALKTHROUGH.md`
  §10. The task text calls out "unlocks 4 cheat fingerprints" — this is
  that gap.
- **To close:** Run `pocs/adll_namedobj/adll_namedobj_frida.js` against
  a live Fortnite service launch; hook captures `rbx` at the 4 probe
  VAs `0x18009bd6d..0x18009bea2`; one hook fires → seed resolved.
- **Time:** 15 min once Fortnite is up on a VM with Frida.

---

#### Gap #6 · Live pcap of EAC-EOS traffic with pin-dead MITM

- **Origin:** `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 2 row 5;
  `EAC_SERVER_PROTOCOL.md` §10 (12 rows); `TLS_PIN_HARNESS.md` §8
- **Unknown:** Full-body WinHTTP worker request capture for every
  backend endpoint beyond what pass-5 pcap decrypt recovered.
  Specifically:
  - Caldera RACP request body (122 B) + response body (511 B) — field set
  - Caldera verdict → launcher-surface string mapping
  - `AntiCheat.Error.IntegrityViolation` body field set
  - SessionEnd / teardown event name
  - DataRouter heartbeat cadence (15–30s inference)
  - HTTP/2 vs HTTP/1.1 ceiling for libcurl-Schannel
- **Why it matters:** `TLS_PIN_HARNESS.md` confirmed the pin pointer is
  NULL (dead code) in service.exe. Every EAC-EOS HTTPS body is MITM-able
  the moment the mitmproxy CA sits in HKLM Root. Converts ~12 [inf]
  rows in `EAC_SERVER_PROTOCOL.md` §10 to [byte] in a single capture.
- **To close:** `mitmproxy --set stream_large_bodies=0 --save-stream-file`
  during a full Fortnite launch → in-game → quit cycle. Trigger a
  known-bad detection (load a blacklisted tool) to force
  IntegrityViolation.
- **Time:** 1 session (~45 min capture + 1 hr body decode).

---

#### Gap #7 · Hash-dispatch runtime log via Frida — 100% API resolution

- **Origin:** `EAC_OBFUSCATION_LAYERS.md` "Known gaps" rows 1 + 2;
  `EAC_KERNEL_DETECTION_MAP.md` §10 row 1; `EAC_RESEARCH_ARC.md` §A
  bullet 2 + §B bullet 2
- **Unknown:** The exact kernel API behind each of the 1176 driver
  `fmix64` sites and 1973 b.dll `splitmix64-m2` sites. Pre-image
  bruteforce against the whole NT6 export set returns zero hits — the
  per-site salts are not pre-computed name hashes.
- **Why it matters:** Resolves the whole hash-dispatch catalog in one
  pass. Every detection-VA → API binding in b.dll and the driver
  becomes concrete, which collapses most of the 1,730 floating-VA
  problem in `DETECTION_CATEGORY_TO_EVENT.md`.
- **To close:** Frida hook on the dispatch call site — log `rcx` + the
  per-site salt immediate; maintain a shadow API table from the OS
  export set; match by invocation pattern.
- **Time:** 2–3 hr first attach (building the hook); then runtime log
  finishes in one play session.

---

#### Gap #8 · Live kernel SSN capture (237 b.dll syscalls)

- **Origin:** `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 1 row 1;
  `EAC_RESEARCH_ARC.md` §4 row 1; `EAC_BINARY_ARCHITECTURE.md` §7 row 3;
  `EAC_USERMODE_DETECTION_MAP.md` §M row 3; `BAN_PIPELINE_WALKTHROUGH.md`
  §10 row 4; `HANDBOOK_INVENTORY_FACTSHEET.md` §6 row 4
- **Unknown:** The 237 b.dll `0F 05` direct-syscall sites' SSN → `Nt*`
  name mapping. Five shared-constant groups narrow to inferred families
  (`NtReadVirtualMemory` / `NtDeviceIoControlFile` / `NtAlloc-or-Protect`
  / `NtQueryInformationProcess`), not concrete names.
- **Why it matters:** Simultaneously resolves most of the IOCTL
  semantic gap (because 13 of 15 IOCTLs use VMP-encoded syscalls).
  Converts b.dll's hash-dispatch surface from [inf] families to [byte]
  names.
- **To close:** WinDbg + `dynamic_capture/G005_generate_windbg_script.py`
  on a non-production host — break on each `0F 05` site, read RAX for
  the SSN, correlate against `ntdll!KiServiceTable` of the running
  Windows build.
- **Time:** 2–4 hr (VM setup + run + name correlation).

---

### Tier C — **CRITICAL × D1** (long-horizon devirt)

---

#### Gap #9 · VMProtect devirt at scale (K0 `0xFF51AFD7ED558CCD`)

- **Origin:** `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 1 row 2;
  `EAC_RESEARCH_ARC.md` §4 row 2
- **Unknown:** Whether the current `tools/NoVmp/` build handles the
  EAC K0 dispatcher cleanly. If yes, 95% of the remaining semantic
  gaps collapse. If no, Souper-based relifting per
  `source_mds/VMPROTECT_DEVIRT_COMPLETE.md`.
- **Why it matters:** Single highest-leverage structural item. Every
  "behind VMP" gap in the handbook terminates here.
- **To close:** NoVmp against the driver's 42 MiB blob, then diff
  against `DETECTION_ioctl_semantics.md`.
- **Time:** Days-to-weeks depending on NoVmp build reach.

---

#### Gap #10 · 13-of-15 IOCTL semantics behind VMP

- **Origin:** `EAC_KERNEL_DETECTION_MAP.md` §10 row 3; `EAC_HOOK_DETECTION.md`
  §L row 1; `EAC_BAN_TRIGGERS_CATALOG.md` §G row 5;
  `BAN_PIPELINE_WALKTHROUGH.md` §10 row 3; `EAC_PROCESS_ENUMERATION.md`
  §M.3 row 4; `EAC_RESEARCH_ARC.md` §A row 1
- **Unknown:** Only `0x22E047` (PE section walker) and `0x22E04B` (VMP
  next-handler template, 24/24 dispatch arithmetic) are byte-recoverable.
  The other 13 IOCTL handlers are RVA + argument-register + output-
  descriptor-shape mapped but semantic labels are inferences.
  Separately: IOCTL `0x22E053` has no plaintext literal in any pinned
  file (`EAC_HOOK_DETECTION.md` §L row 1) — either VMP-obscured,
  runtime-assembled, or invented upstream.
- **Why it matters:** Each resolved handler collapses one driver↔svc
  causal arc in `BAN_PIPELINE_WALKTHROUGH.md`.
- **To close:** Devirt (Gap #9) or dynamic tracing with
  `tools/ioctl_logger/` + ProcMon on `\\.\EasyAntiCheat_EOS`.
- **Time:** Each handler ~1–2 hr with dynamic trace.

---

#### Gap #11 · 42 MiB VMP exec blob at driver `0x14038d000`

- **Origin:** `BAN_PIPELINE_WALKTHROUGH.md` §10 row 14;
  `EAC_SESSION_LIFECYCLE.md` §Q row 2; `EAC_BAN_TRIGGERS_CATALOG.md`
  §G rows 10 + 11; `EAC_MEMORY_INTEGRITY.md` §N rows 2 + 3
- **Unknown:** Hashed cheat-driver kernel blacklist, 24-rule in-driver
  signature DB (byte patterns at `.rdata 0x2dd020..0x312850` concrete,
  module targets inside the blob), driver's shadow hash-table base,
  `MmBigPoolTable` resolution pattern, the byte written when a kernel
  scan rule fires.
- **Why it matters:** Each resolved item converts one kernel-side
  detection claim from [inf] to [byte].
- **To close:** Full devirt (Gap #9) + Unicorn-emulate single VMENTER
  with K0 to locate first table load.
- **Time:** Weeks (paired with Gap #9).

---

### Tier D — **HIGH × EASY** (opportunistic, each <1 hr)

---

#### Gap #12 · Schema B parser for 1856/2204 Argo hosts

- **Origin:** `ARGO_SERVICE_TAXONOMY.md` §8 bullet 1;
  `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 4 row 15; `EAC_RESEARCH_ARC.md`
  §D row 1
- **Unknown:** 84% of Argo hosts use a different schema than the strict
  `{4hex}-{env}-{app}-{region}` form. Top-apps count of 209 undercounts
  the true unique-app diversity — real number probably 400–600.
- **Why it matters:** Converts `ARGO_SERVICE_TAXONOMY.md` from parses-16%
  to parses-majority; surfaces app names that may include `eac`, `anti`,
  `caldera`, `integrity` — any such hit contradicts §6's finding and is
  first-of-kind leak evidence.
- **To close:** Second regex pass against the raw host list at
  `recon/everything/fastwins/B_ct_new_zones.json`.
- **Time:** 20–30 min of regex iteration.

---

#### Gap #13 · 648 `.internal.*` hosts unparsed after Schema A+B

- **Origin:** `SESSION_FINDINGS_2026-12-07.md` §9 row 4;
  `EAC_RESEARCH_ARC.md` §D row 2; `EAC_HANDBOOK_MASTER_INDEX.md` §5
  Tier 4 row 16; `HANDBOOK_INVENTORY_FACTSHEET.md` §6 row 15
- **Unknown:** Schema C/D parsing for the remaining 648 hosts that fit
  neither Schema A nor B.
- **Why it matters:** Final 8–10% of the Argo catalog. Same payoff
  curve as Gap #12.
- **To close:** Two more regex variants.
- **Time:** 10 min.

---

#### Gap #14 · Setup.exe wrapper indirect-call paths re-walk

- **Origin:** `SESSION_FINDINGS_2026-12-07_ROUND3.md` §5 bullet 3;
  `EAC_BYPASS_SURFACE_ANALYSIS.md` §B.3; `HANDBOOK_INVENTORY_FACTSHEET.md`
  §6 row 17
- **Unknown:** Only direct `E8 rel32` CALLs to `0x43f790` were scanned.
  Indirect `call [mem]` / `call reg` targets that could resolve to the
  pin wrapper at runtime are unenumerated. Also: Setup.exe is **not in
  the working folder** at 2026-12-07 — all §B byte anchors are
  inherited-from-Round-3, not re-verified.
- **Why it matters:** The pin-dead claim for Setup.exe rests on these
  indirect paths being empty. Without the binary in-tree, the claim is
  [inf].
- **To close:** Reintroduce `EasyAntiCheat_EOS_Setup.exe` into the
  working folder → re-walk `0x43f790` → enumerate writers to
  `[reg+0x9c0]` + `[reg+0x9c4]` across full `.text` → scan indirect
  call targets.
- **Time:** 20 min with existing `pin_static_xref.py`.

---

#### Gap #15 · CF Access JWKS retry at `/cdn-cgi/access/certs`

- **Origin:** `EAC_RESEARCH_ARC.md` §D bullet 6; `EAC_HANDBOOK_MASTER_INDEX.md`
  §5 Tier 4 row 20; `HANDBOOK_INVENTORY_FACTSHEET.md` §6 row 18
- **Unknown:** JWKS content for `epicgamesinc.cloudflareaccess.com` —
  previous probes returned no JSON.
- **Why it matters:** Promotes the CF Access plane in
  `EPIC_IDENTITY_PLANES.md` §2 from banner-based to key-anchored. Also:
  155-wordlist tries produced 0 hits for the `aud`-tag enumeration —
  retry with a wider dictionary is cheap.
- **To close:** Probe `/cdn-cgi/access/certs` in a quiet window; fall
  back to Cloudflare tunnel docs if the endpoint is tenant-renamed.
- **Time:** 10 min.

---

#### Gap #16 · Fab dangling-CNAME probe set (17 NXDOMAIN hosts)

- **Origin:** `EAC_RESEARCH_ARC.md` §4 row 7; `EAC_HANDBOOK_MASTER_INDEX.md`
  §5 Tier 5 row 23; `FAB_DNS_DEAD_REPORT.md` (whole doc);
  `SESSION_FINDINGS_2026-12-07_ROUND4.md` §4 bullet 4
- **Unknown:** Takeover status for 17 NXDOMAIN hosts across 4 resolvers.
  `support.fab.com` specifically is DNS-live but TLS/TCP-dead on every
  probed path — classic dangling-origin fingerprint.
- **Why it matters:** Subdomain-takeover is a confirmed weakness on
  Fab.com if any of the 17 have a CNAME pointing at an unclaimed
  resource. Low effort, meaningful finding if it hits.
- **To close:** `CNAME → takeover-candidates` Python; passive, no
  Authorization. For `support.fab.com` the active takeover check
  requires written auth (see Gap #30).
- **Time:** 15 min for the dangling check; add 20 min for a full CT
  cross-check.

---

#### Gap #17 · Round-3 `0oa3RMCBGBxL4qOsYvlp` byte-recheck

- **Origin:** `SESSION_FINDINGS_2026-12-07_ROUND4.md` §4 bullet 1 + §5
  bullet 6; `OKTA_CLIENTID_CATALOG.md` "Open questions" rows 1–2;
  `SESSION_FINDINGS_2026-12-07_ROUND5.md` §2.1 limitation
- **Unknown:** Whether that ID sat next to `clientId:` / a hidden-input
  / an `OktaSignIn({…})` config block, or inside an opaque base64-URL
  token. Round-5 scanner only persisted the first 2048 chars of body;
  the match sits in bytes 2049–41813 of a 41813-byte widget body.
- **Why it matters:** Round-5 marked it as a FALSE-POSITIVE via four
  indirect signals; a direct ±128-context anchor would promote the
  verdict from [inf] to [byte].
- **To close:** Re-run Round-3 scraper with full-body persistence +
  Round-4 §2.4 anchoring filter at capture time.
- **Time:** 30 min (hardened scanner + one re-scrape).

---

#### Gap #18 · MetaHuman Creator client-JS SaaS-key extraction

- **Origin:** `SESSION_FINDINGS_2026-12-07_ROUND5.md` §4 bullet 5
- **Unknown:** Sentry DSN (public, reveals project ID / org) and
  Launchdarkly SDK key (public, names flag taxonomy). Three A-records
  on a small Node.js origin pool unmapped against AWS allocations.
- **Why it matters:** Both keys are public-by-design but not catalogued.
  Flag taxonomy is useful for correlating with the `agentic` Argo
  tenant and the moderation-adjacent `AntiCheat.*` appeal pipeline
  hypothesized in `EPIC_AI_SURFACE.md` §9.
- **To close:** Fetch client JS bundle + grep for `SENTRY_DSN` and LD
  SDK key prefixes.
- **Time:** 15 min.

---

#### Gap #19 · `credentialdirectory.unrealengine.com` real favicon mmh3

- **Origin:** `SESSION_FINDINGS_2026-12-07_ROUND3.md` §5 bullet 4;
  `SESSION_FINDINGS_2026-12-07_ROUND5.md` §2.2 Spotlight footnote
- **Unknown:** The real per-tenant favicon bytes. Passive HTTP returns
  the SPA shell HTML on every guessed favicon path; mmh3 was computed
  against the wrong bytes.
- **Why it matters:** Promotes the Accredible Spotlight tenant class
  from single-member to multi-member via Shodan-style dork.
- **To close:** JS-executing probe (Playwright / Chromium) to read
  `<link id="themeFavicon">` href populated at runtime; pull Angular
  theme asset bundle; compute mmh3 properly.
- **Time:** 30 min with existing Playwright setup.

---

### Tier E — **HIGH × A1/A2** (live attach or active probe required)

---

#### Gap #20 · 4 adll named-object plaintexts (post-#5 r11 seed)

- **Origin:** `EAC_NAMED_OBJECT_DETECTIONS.md` §G.1 rows 1 + 3;
  `EAC_USERMODE_DETECTION_MAP.md` §M row 1
- **Unknown:** Plaintext names for the 3 OpenEventW + 1 OpenFileMappingW
  probes. Blocked on Gap #5.
- **Why it matters:** Adds 4 cheat-tool-specific fingerprints to the
  detection catalog. Also: probe A5's mapping sentinel `0x9B9BDCD5`
  (§A.3) resolves at the same time — the `rbx * K_4` decrypt is the
  last unknown.
- **To close:** Run `pocs/adll_namedobj/adll_namedobj_decrypt.py` after
  Gap #5's seed lands. Alternatively (parallel path): known-plaintext
  attack assuming lpName starts with `Global\` (UTF-16LE) and inverting
  the first chunk — resolves the 2^64 seed space to a small candidate
  set (`EAC_NAMED_OBJECT_DETECTIONS.md` §G.1 row 1).
- **Time:** 5 min once seed is captured; 1–2 hr for the known-plaintext
  path if Frida isn't available.

---

#### Gap #21 · `pin_frida.js` redundancy check

- **Origin:** `TLS_PIN_HARNESS.md` §8 row 4; `EAC_HANDBOOK_MASTER_INDEX.md`
  §5 Tier 2
- **Unknown:** Runtime confirmation that the pin pointer is NULL (not
  just in static analysis). Also: whether there is a second, unlinked
  libcurl path (separately-compiled libcurl copy elsewhere) that
  reaches a different pin-check implementation.
- **Why it matters:** Promotes `TLS_PIN_HARNESS.md` from
  static-byte-anchored to static+dynamic concordance. One live attach
  upgrades the dossier's verdict tier.
- **To close:** Run `pocs/tls_pin/pin_frida.js` against the live service;
  3 Interceptor hooks already scaffolded.
- **Time:** 15 min once Fortnite is up.

---

#### Gap #22 · ETW on `AntiCheat.*` event binding (1,730 floating VAs)

- **Origin:** `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 1 row 3;
  `EAC_RESEARCH_ARC.md` §B row 2 + §4 row 3; `BAN_PIPELINE_WALKTHROUGH.md`
  §10 row 2; `EAC_BAN_TRIGGERS_CATALOG.md` §G row 6
- **Unknown:** 1,730 of 2,493 detection VAs cannot be statically bound
  to a concrete `AntiCheat.*` event name; labeled "cross-binary IPC"
  only.
- **Why it matters:** This is the single largest floating-fact bucket
  in the handbook. Converts the whole detection-trigger-to-event
  cross-reference to [byte] in one play session.
- **To close:** `dynamic_capture/G006_capture_etw.ps1` with live
  play-session; cross-reference against
  `source_mds/DETECTION_trigger_to_event_xref.md`.
- **Time:** 1 live match + 2 hr post-process.

---

#### Gap #23 · DeviceIoControl → svc receive bridge (IPC root-cause)

- **Origin:** `BAN_PIPELINE_WALKTHROUGH.md` §10 row 1;
  `EAC_SESSION_LIFECYCLE.md` §Q rows 5 + 6; `EAC_KERNEL_DETECTION_MAP.md`
  §10 row 4; `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 1 row 4;
  `EAC_RESEARCH_ARC.md` §B row 1 + §4 row 4
- **Unknown:** `DeviceIoControl` is absent from svc's IAT and strings.
  A driver-result → svc-receive → event → POST causal join has not been
  recovered. The shared-memory + named-event handshake is suspected but
  not byte-anchored to the receive path.
- **Why it matters:** This is the central remaining chain gap. Resolves
  the join between kernel-side detection and the DataRouter POST that
  carries the verdict.
- **To close:** `tools/ioctl_logger/` + `dynamic_capture/G005_*` +
  ProcMon on `\\.\EasyAntiCheat_EOS` device + service shared-memory
  monitoring + ETW `Microsoft-Windows-Kernel-File` on IRP trace.
- **Time:** 2–3 hr with all tools attached.

---

#### Gap #24 · `ProtectMessage` session-key Frida hook

- **Origin:** `EAC_EOS_SDK_INTEGRATION.md` §I bullet 1 + bullet 4;
  `EAC_SERVER_PROTOCOL.md` §10 row 8; `EAC_SESSION_LIFECYCLE.md` §Q row 7
- **Unknown:** Byte layout of the `ProtectMessage` envelope + AES-GCM
  key schedule + session-key rotation period. Community still treats it
  opaque.
- **Why it matters:** Promotes the entire EOSSDK AntiCheat* message
  surface from [ext] to [byte]. Opens the possibility of emulator-side
  Protect/Unprotect round-trip in `pocs/eac-emu-stub/`.
- **To close:** Frida hook on `ProtectMessage` inside EOSSDK at session
  mint; dump key material.
- **Time:** 2 hr (hook build + key dump + schema decode).

---

#### Gap #25 · Caldera RACP body capture

- **Origin:** `EAC_SERVER_PROTOCOL.md` §10 rows 1–3 + 14;
  `BAN_PIPELINE_WALKTHROUGH.md` §10 row 5;
  `HANDBOOK_INVENTORY_FACTSHEET.md` §6 row 9
- **Unknown:** Request body (122 B), response body (511 B), verdict →
  launcher-surface string mapping, Bearer source (EOS Platform vs
  separate publickey-service-live token).
- **Why it matters:** `Caldera` is the identity-bridge pivot. Zero
  mentions in `source_mds/` — a successful body capture fills the one
  blank spot in the pre-launch gate story.
- **To close:** mitmproxy pass-5 with `--save-stream-file` during a
  deny-verdict trigger (force Secure Boot off in VM).
- **Time:** Overlap with Gap #6.

---

#### Gap #26 · HVCI/VBS observable-vs-actual on Windows 11 24H2

- **Origin:** `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 2 row 8;
  `EAC_RESEARCH_ARC.md` §C row 2
- **Unknown:** Whether `source_mds/G027_HVCI_VBS_SECUREBOOT_AB_DOSSIER.md`'s
  A/B capture recipe produces the expected signal on a modern Win11
  build.
- **Why it matters:** Verifies that the kernel-posture claims in
  `EAC_KERNEL_DETECTION_MAP.md` §G hold on current Windows. If they
  don't, the detection surface for HVCI-off hosts needs re-walking.
- **To close:** Run the G027 A/B kit on a 24H2 VM.
- **Time:** 1 hr setup + 20 min run.

---

#### Gap #27 · Minifilter denial semantics at scale

- **Origin:** `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 2 row 7;
  `EAC_RESEARCH_ARC.md` §C row 1
- **Unknown:** Full predicate tree over the 73 handler-exit classes in
  `source_mds/FULL_73_HANDLER_EXIT_CLASSES.md`.
  `source_mds/DRIVER_FLT_DENY_PATH_PROBE.md` has the path probe; the
  union is not yet built.
- **Why it matters:** Converts minifilter denial from case-walked to
  catalog-complete.
- **To close:** Write the join query between path-probe output and
  handler-exit class → run it.
- **Time:** 1 hr.

---

### Tier F — **HIGH × X1** (requires written auth before active probe)

---

#### Gap #28 · MCP `/mcp/oauth/register` anonymous-registration gate

- **Origin:** `SESSION_FINDINGS_2026-12-07_ROUND3.md` §4 bullet 2 + §5
  bullet 7; `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 4 row 21;
  `EAC_RESEARCH_ARC.md` §D row 7
- **Unknown:** Whether the RFC 7591 registration endpoint on
  `leela.on.epicgames.com`, `collab.on.epicgames.com`,
  `collabhub.on.epicgames.com` actually accepts anonymous registration
  (the metadata lists no `initial_access_token` requirement, but that's
  a configuration default).
- **Why it matters:** This is the task text's row (d): *"MCP OAuth 2.1
  /register accepts-anon test — requires written auth."* An
  anonymous-accepting endpoint is a high-severity finding.
- **To close:** Single POST with a benign body to each endpoint —
  **after** Epic's written authorization.
- **Time:** 5 min probe; blocked indefinitely on auth.

---

#### Gap #29 · Portico Okta app internal provisioning verification

- **Origin:** `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 4 row 18;
  `EAC_RESEARCH_ARC.md` §D row 4; `OKTA_CLIENTID_CATALOG.md` "Open
  questions" row 4
- **Unknown:** Whether the Portico Okta app `0oa1ncdmczgMCQtpZ0x8` is
  still provisioned (verified DNS-dead at public edge). Also: whether
  Portico uses the same shared `0oa1ms0cauumYGwWm0x8` client or its own.
- **Why it matters:** Public-edge NXDOMAIN doesn't mean the app is
  decommissioned — may still accept traffic over Twingate / VPN. Only
  verifiable from inside.
- **To close:** Insider access or Portico re-exposure monitor (passive,
  Gap #62 territory).
- **Time:** Blocked.

---

#### Gap #30 · `support.fab.com` dangling-CNAME subdomain-takeover

- **Origin:** `SESSION_FINDINGS_2026-12-07_ROUND4.md` §4 bullet 4 +
  Round-5 §4; `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 4 row 19;
  `EAC_RESEARCH_ARC.md` §D row 5
- **Unknown:** Active takeover status. DNS-live but TLS/TCP-dead on
  every probed path.
- **Why it matters:** If the CNAME points at an unclaimed resource,
  takeover is doable. High-value if so; unreportable without auth.
- **To close:** Active takeover attempt with written auth.
- **Time:** Blocked.

---

#### Gap #31 · Twingate connector topology map

- **Origin:** `SESSION_FINDINGS_2026-12-07.md` §9 row 5;
  `HANDBOOK_INVENTORY_FACTSHEET.md` §6 row 16
- **Unknown:** Twingate connector topology — out-of-scope for passive
  recon. Requires an active Twingate client to probe.
- **Why it matters:** Twingate is Epic's VPN-equivalent. Topology map
  would show which `.internal.*` zones resolve through which connector.
- **To close:** Written auth + active Twingate client.
- **Time:** Blocked.

---

#### Gap #32 · ULP corpus full sweep (720 GB)

- **Origin:** `ULP_WORKFORCE_AUDIT.md` §7 row 3;
  `HANDBOOK_INVENTORY_FACTSHEET.md` §6 row 20
- **Unknown:** Workforce hits in the untouched remainder of `D:\ulp.csv`.
  First-slice rate (1 per 735 hits) extrapolates to ~2–5 additional
  `@epicgames.com` hits across the rest of the corpus.
- **Why it matters:** `carlos.luevanos@epicgames.com` is the only
  confirmed workforce credential so far. Each additional hit adds one
  verified high-value target.
- **To close:** Resume grep from the stop point; `triage_and_osint.py`
  pipeline already written.
- **Time:** 6–12 hr grep (I/O-bound on 720 GB).

---

### Tier G — **HIGH × X2/X3** (structurally unobtainable)

---

#### Gap #33 · pbrules.bin AES-GCM key

- **Origin:** `EAC_PROCESS_ENUMERATION.md` §M.3 row 3;
  `EAC_SERVER_PROTOCOL.md` §10 row 9; `EAC_BAN_TRIGGERS_CATALOG.md` §G
  row 4
- **Unknown:** AES-GCM key for pbrules.bin. Present in a.dll runtime
  `.data` but not located; may be TPM-wrapped.
- **To close:** Dynamic key extraction from live a.dll memory — only
  works if the key is not TPM-wrapped. If TPM-wrapped: X3 hardware.
- **Time:** 1–2 hr if memory-resident; blocked if TPM.

---

#### Gap #34 · Backend correlation ML

- **Origin:** `EAC_BAN_TRIGGERS_CATALOG.md` §G row 1;
  `EAC_EMULATION_SPEC.md` §H row "Backend correlation ML"
- **Unknown:** Actual correlation functions that turn Severity-1 soft
  flags into `BackendViolation (7)` bans.
- **Why it matters:** The input (REPORT_FLAG / Abnormal*) and the
  output (vtable callback fires with reason=7 or 10) are both known.
  The function between them is server-side only.
- **To close:** Unobtainable from client.

---

#### Gap #35 · `BackendViolation (7)` wire shape

- **Origin:** `EAC_BAN_TRIGGERS_CATALOG.md` §G row 7;
  `BAN_PIPELINE_WALKTHROUGH.md` §5.3
- **Unknown:** Zero occurrences of `[AntiCheatServer][ClientActionRequired]`,
  `ApplyLocalTemporaryBan`, `TemporaryBan`, `QueuePeerKick` in the
  pinned DLLs. May live in the dedicated-server build or Fortnite host.
- **To close:** Dedicated-server pinned sample acquisition + re-parse.
- **Time:** Blocked on sample.

---

#### Gap #36 · Signing keys (HSM)

- **Origin:** `EAC_EMULATION_SPEC.md` §H row "Signing keys (any)"
- **Unknown:** All of them. On Epic's HSMs.
- **To close:** Unobtainable. Hard wall.

---

### Tier H — **MEDIUM × EASY** (static re-scans, each <1 hr)

---

#### Gap #37 · Acquired-product-domain CT sweep

- **Origin:** `SESSION_FINDINGS_2026-12-07_ROUND5.md` §4 bullet 3
- **Unknown:** CT history for Twinmotion (own TLD, missed by Round-2),
  Capturing Reality, Rad Game Tools, Quixel, Beamdog-era acquisitions,
  Houseparty (retired).
- **Why it matters:** Sibling vanity TLDs sometimes host workforce
  tooling that bridges back to Epic's main identity plane.
- **To close:** WHOIS + CT sweep × 6 acquired brands.
- **Time:** 45 min.

---

#### Gap #38 · Censys/Shodan Spotlight CF beacon dork

- **Origin:** `SESSION_FINDINGS_2026-12-07_ROUND4.md` §4 bullet 5
- **Unknown:** Whether Epic's `credentialdirectory.unrealengine.com`
  lands in the beacon set `f49c8cdc05ad431bb14e6a3aed91be84`.
- **To close:** One Censys / Shodan query.
- **Time:** 5 min.

---

#### Gap #39 · CORS reflection on www.fab.com

- **Origin:** `SESSION_FINDINGS_2026-12-07_ROUND4.md` §4 bullet 6 + §5
  bullet 4
- **Unknown:** All 12 fab.com Round-4 probes were bare GETs without
  `Origin:`; reflection untested.
- **To close:** Replay 12 probes with `Origin: https://evil.example`.
- **Time:** 15 min.

---

#### Gap #40 · EOS SDK 3.6a vs 3.6b export delta

- **Origin:** `EAC_BINARY_ARCHITECTURE.md` §7 row 7
- **Unknown:** Three export-name deltas (1089 − 1086) between the pinned
  build (3.6a) and a newer build (3.6b).
- **To close:** `pefile.PE(...).DIRECTORY_ENTRY_EXPORT` set-diff on the
  two EXE copies.
- **Time:** 5 min.

---

#### Gap #41 · WinTrust GUID byte-anchors in driver

- **Origin:** `EAC_MEMORY_INTEGRITY.md` §N row 1;
  `EAC_BYPASS_SURFACE_ANALYSIS.md` §B.4
- **Unknown:** Direct byte search returns zero hits for both WinTrust
  GUIDs in the driver image. Live-dump record exists in the factsheet;
  on-disk sweep does not find them.
- **To close:** Kernel-debugger open of the live driver image → search
  `.rdata` for the two 16-byte GUIDs around expected offset
  `~0x002fff??`.
- **Time:** 20 min with WinDbg.

---

#### Gap #42 · `MmBigPoolTable` resolution pattern

- **Origin:** `EAC_MEMORY_INTEGRITY.md` §N row 3
- **Unknown:** Exact byte pattern driver uses to locate the non-exported
  `MmBigPoolTable`. Pattern-matcher loop nearby the FNV1a-64 hits
  (`0x001b5c43` first).
- **To close:** Diff driver `.text` around those hits.
- **Time:** 30 min.

---

#### Gap #43 · Scan-worker state-block struct layout

- **Origin:** `EAC_MEMORY_INTEGRITY.md` §N row 4
- **Unknown:** Full 0x40-byte state-block definition at `+0x4e8`; shape
  recorded in `source_mds/29_per_thread_context_table.md`, layout still
  [inf].
- **To close:** Walk the field writers in the scan worker body.
- **Time:** 45 min.

---

#### Gap #44 · `Iuebesks` token resolution

- **Origin:** `EAC_OBFUSCATION_LAYERS.md` gap 5
- **Unknown:** Not English, sits between two VM-related error strings
  in the error-string blob. Likely internal codename for the anti-VM
  subroutine; could also be a typo for a sibling detection class.
- **To close:** Grep `source_mds/` + UC forum for `Iuebesks`; check the
  Nov-2022 adll build for the same token.
- **Time:** 10 min.

---

#### Gap #45 · Per-site C_site constant catalog (1176 fmix64 sites)

- **Origin:** `EAC_OBFUSCATION_LAYERS.md` gap 1
- **Unknown:** The per-site second poly-constant that varies per
  dispatch call site. Prerequisite for Gap #7 (hash→name inverse table).
- **To close:** Disassemble each site, pull the second movabs.
- **Time:** 1 hr with Capstone sweep.

---

### Tier I — **MEDIUM × A1/A2**

Each needs a live attach or ETW capture but closes a specific question.

- **#46** PatchGuard coexistence byte-anchoring —
  `EAC_HANDBOOK_MASTER_INDEX.md` §5 Tier 2 row 9; `EAC_RESEARCH_ARC.md`
  §C row 3
- **#47** Named-pipe frame magic / opcode numeric values —
  `EAC_SERVER_PROTOCOL.md` §10 row 15; `EAC_SESSION_LIFECYCLE.md` §Q
  row 1
- **#48** Server→client ban-enforcement message path (`UnprotectMessage`
  zero direct callers) — `BAN_PIPELINE_WALKTHROUGH.md` §10 row 6;
  `EAC_SESSION_LIFECYCLE.md` §Q row 13
- **#49** DataRouter heartbeat cadence — `EAC_SERVER_PROTOCOL.md` §10
  row 6 (just awk pass-5 flow file)
- **#50** `curl_easy_setopt` hook (base.cer role: integrity cert vs
  CURLOPT_CAINFO) — `EAC_SERVER_PROTOCOL.md` §10 row 13
- **#51** CORS probe scope widen — `SESSION_FINDINGS_2026-12-07_ROUND5.md`
  §5 bullet 7
- **#52** Launcher-only direct IOCTLs — `EAC_SESSION_LIFECYCLE.md` §Q
  row 10
- **#53** b.dll → svc shared-memory layout — `EAC_SESSION_LIFECYCLE.md`
  §Q row 9
- **#54** svc main-loop cadence — `EAC_SESSION_LIFECYCLE.md` §Q row 12

### Tier J — **MEDIUM × X1**

- **#55** crt.sh `%.on.epicgames.com` re-probe via Censys/Facebook CT
  fallback — `SESSION_FINDINGS_2026-12-07_ROUND4.md` §4 bullet 2
- **#56** Censys cert-history cross-check on Round-4 §2.1 three serials
  — `SESSION_FINDINGS_2026-12-07_ROUND4.md` §5 bullet 1
- **#57** Deeper per-host coverage on auth-plane sweep (admin consoles,
  SPA bundles, config endpoints beyond 40-req window) —
  `SESSION_FINDINGS_2026-12-07_ROUND4.md` §5 bullet 7

### Tier K — **LOW × EASY** (reference / completeness)

- **#58** CodeView GUID all-zero + `01` age on a.dll and b.dll — custom
  `link.exe` plugin? — `EAC_BINARY_ARCHITECTURE.md` O8
- **#59** Three unsigned driver sections (VMP arenas) — stripped-name
  semantics — `EAC_BINARY_ARCHITECTURE.md` §7 row 4
- **#60** Setup.exe `GuardFlags=0x10017500` bit 0x10000 meaning
  (XFG vs custom) — `EAC_BINARY_ARCHITECTURE.md` §7 row 5
- **#61** `embedded_launcher_cert.der` + `epic_games_cert.der` openssl
  parse — `EAC_BINARY_ARCHITECTURE.md` §7 row 6
- **#62** Round-4 topology-split counterexample watch (any Okta-fronted
  public surface OR any EAS-fronted internal surface) —
  `SESSION_FINDINGS_2026-12-07_ROUND4.md` §4 bullet 8
- **#63** `p4-swarm.epicgames.net` quiet-resolver follow-up —
  `SESSION_FINDINGS_2026-12-07_ROUND5.md` §4 bullet 6

### Tier L — **LOW × A1** (emulator distinguishers)

Each marks a signal that distinguishes real-Epic from `pocs/eac-service-emu/`
output. Used to tighten the emulator, not to attack production.
Source: `EAC_EMULATION_SPEC.md` §I.1 – §I.3.

- **#64** Response-header fingerprint per host (Server banner, X-EOS-
  Request-Id, X-Amz-Cf-Pop, STS)
- **#65** HTTP/2 vs HTTP/1.1 ceiling for libcurl-Schannel paths
- **#66** TLS cipher downgrade (TLS 1.1 ClientHello) rejection check
- **#67** Timing fingerprint correlation (p50/p99 latency distribution
  vs real CloudFront edge)

### Tier M — **LOW × X2** (community-reported, not byte-verified)

- **#68** `gpumgrGetGpu` kernel probe — `EAC_BAN_TRIGGERS_CATALOG.md`
  §G row 9 (UC 781475 realcpfreak67 post 4888269)
- **#69** PCI RedHat/QEMU device blocklist specifics —
  `EAC_BAN_TRIGGERS_CATALOG.md` §G row 8 (UC 781475 NotATrap post
  4888251, 2026-11-30)
- **#70** ViolationType sub-enum numeric mapping (only `IntegrityCatalog`
  string in DLL [byte]; sub-enum values [inf] from public headers) —
  `EAC_EOS_SDK_INTEGRATION.md` §I bullet 2

---

## §3 Known high-value items (from this research arc's task text)

Cross-indexed against the matrix above. These are the six items the
driving workflow called out by name; each is grounded in a prior
dossier.

| Task text item | Matrix row | Origin dossier |
|---|---|---|
| (a) adll r11 seed via Frida — unlocks 4 cheat fingerprints | **#5** + **#20** | `ADLL_NAMEDOBJ_INVENTORY.md` §9 · `pocs/adll_namedobj/adll_namedobj_frida.js` |
| (b) Statuspage /api/v2/*.json harvest — unlocks Epic SRE service catalog | **#1** | `SESSION_FINDINGS_2026-12-07_ROUND5.md` §4 bullet 2 |
| (c) .ol.epicgames.com full enumeration — sibling Fortnite-backend zone | **#2** | `SESSION_FINDINGS_2026-12-07_ROUND5.md` §4 bullet 1 |
| (d) MCP OAuth 2.1 /register accepts-anon test — requires written auth | **#28** | `SESSION_FINDINGS_2026-12-07_ROUND3.md` §4 bullet 2 |
| (e) Live pcap of EAC-EOS traffic with pin-dead MITM — unlocks server protocol in full | **#6** (+ **#25**) | `TLS_PIN_HARNESS.md` §8 · `EAC_SERVER_PROTOCOL.md` §10 |
| (f) Hash-dispatch runtime log (Frida) — 100% API resolution | **#7** | `EAC_OBFUSCATION_LAYERS.md` "Known gaps" rows 1+2 · `EAC_KERNEL_DETECTION_MAP.md` §10 row 1 |

---

## §4 How to use this index

1. **Picking the next task.** Start at Tier A. Finish Tier A before
   escalating to A2/kernel work in Tier B. Tier C is strategic — if
   NoVmp handles K0, everything in Tier C collapses in one effort; if
   it doesn't, Tier C becomes a research-group project.
2. **When a gap closes.** Move the entry to a new §5 "Closed" section
   in a subsequent revision of this file. Do not silently delete —
   `EAC_HANDBOOK_REWORK_LOG.md` house rule applies (drop-and-track,
   never drop-and-hide).
3. **When a new gap surfaces.** Add it with a byte-anchored origin
   citation — same shape as the rows above. Every entry must cite a
   prior dossier; no new gaps invented here.
4. **Cross-reference etiquette.** Cite `(matrix-row-number)` when a
   downstream dossier wants to point at a specific research TODO — e.g.
   "Gap #5 (ADLL r11 seed)" is the canonical handle. Row numbers in §2
   are stable; tier labels may shift.

---

## §5 Summary — three sentences

The handbook's biggest standing unknowns are **#5 adll r11 seed**,
**#7 hash-dispatch runtime log**, and **#8 live kernel SSN capture** —
each is one live Fortnite attach away, each collapses a dossier chain,
and each is scaffolded by a script already in `pocs/` or
`dynamic_capture/`. The highest-leverage structural item is **#9
VMProtect devirt** — unblocks Tiers C and most of I at once, but is
weeks of tooling work. The **easiest four cell** (Tier A: Statuspage
harvest, `.ol` enumeration, crt.sh retries, base64-decode) is open-and-
close in a single afternoon and should ship first.
