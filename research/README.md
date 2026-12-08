# research/

Flat research notes that didn't fit the numbered reading order under
`docs/`. Each file is self-contained — one surface, one write-up. These
are working documents: the master dossier (`FORTNITE_EAC_COMPLETE.md`)
rolls their verified findings into the structural reference.

Think of `docs/` as the reference manual and `research/` as the bench
notebook pages they were derived from.

---

## EAC — binary + runtime surface

| File | What it covers |
|-|-|
| [`EAC_BINARY_ARCHITECTURE.md`](EAC_BINARY_ARCHITECTURE.md) | PE layout of the four shipped EAC components (driver + agent + launcher DLL + service EXE) — sections, sizes, section-level entropy, 7-section vs 11-section layouts, SE handler counts, CFG state, relocation profile |
| [`EAC_SOURCE_BINARIES_MANIFEST.md`](EAC_SOURCE_BINARIES_MANIFEST.md) | SHA-256 pin of every binary used in this pass, with source (CDN / shipped) and date |
| [`EAC_OBFUSCATION_LAYERS.md`](EAC_OBFUSCATION_LAYERS.md) | VMProtect layout, the custom second-stage VM interpreter, CFG flattening, anti-dump + anti-debug probes, Themida absence check |
| [`EAC_HASH_DISPATCH_CATALOG.md`](EAC_HASH_DISPATCH_CATALOG.md) | Every call-site that takes a function-name hash — murmur fmix64 constant, splitmix64 constant, per-module distribution |
| [`EAC_CRYPTO_PRIMITIVES.md`](EAC_CRYPTO_PRIMITIVES.md) | AES-GCM pipe framer, mbedTLS static link, RSA session signing, SHA-256 catalogue path |
| [`EAC_STATIC_TOOLKIT.md`](EAC_STATIC_TOOLKIT.md) | The static-analysis pipeline used throughout the pass — Ghidra project layout, NoVmp, VTIL fallback, capa signatures |
| [`EAC_DYNAMIC_TOOLKIT.md`](EAC_DYNAMIC_TOOLKIT.md) | Live-capture pipeline — ETW, ProcMon, mitm, pipe sniffing, VAD walker |

## EAC — detection + enforcement

| File | What it covers |
|-|-|
| [`EAC_KERNEL_DETECTION_MAP.md`](EAC_KERNEL_DETECTION_MAP.md) | Every kernel-side observation point: callbacks, filter driver hooks, ETW-TI subscription, VAD walker, module-load trap |
| [`EAC_USERMODE_DETECTION_MAP.md`](EAC_USERMODE_DETECTION_MAP.md) | Every user-mode scanner the agent runs, with trigger cadence and the `REPORT_*` opcode it drives |
| [`EAC_HOOK_DETECTION.md`](EAC_HOOK_DETECTION.md) | The `.text` / IAT / EAT / VEH integrity checks plus per-module inline-hook baseline |
| [`EAC_MEMORY_INTEGRITY.md`](EAC_MEMORY_INTEGRITY.md) | VAD type check, mapped-vs-disk section SHA, reflective-DLL class, RWX VadPrivate + MZ/PE catch |
| [`EAC_PROCESS_ENUMERATION.md`](EAC_PROCESS_ENUMERATION.md) | How the service enumerates adjacent processes — parent, token, parent-image, suspicious-DLL set |
| [`EAC_NAMED_OBJECT_DETECTIONS.md`](EAC_NAMED_OBJECT_DETECTIONS.md) | Named-event / named-pipe / shared-memory inventory the scanner enumerates and flags on |
| [`EAC_BAN_TRIGGERS_CATALOG.md`](EAC_BAN_TRIGGERS_CATALOG.md) | Full list of what causes a ban, with the flag family (`0x10xx`–`0x1Dxx`) and severity each produces |
| [`EAC_BYPASS_SURFACE_ANALYSIS.md`](EAC_BYPASS_SURFACE_ANALYSIS.md) | What survives each check — external read paths, signed-module code caves, DMA, Linux-Proton kcore read class |
| [`EAC_SESSION_LIFECYCLE.md`](EAC_SESSION_LIFECYCLE.md) | Session token + nonce + challenge/response chain, service handshake, PsCreateProcess re-attach path |
| [`EAC_EMULATION_SPEC.md`](EAC_EMULATION_SPEC.md) | What the five PoCs must satisfy to look like a real EAC install to Fortnite |
| [`EAC_SERVER_PROTOCOL.md`](EAC_SERVER_PROTOCOL.md) | What goes on the wire to `api.epicgames.dev` — report shape, correlation IDs, flag encoding, retry curves |
| [`EAC_EOS_SDK_INTEGRATION.md`](EAC_EOS_SDK_INTEGRATION.md) | EOS SDK touchpoints the game calls — `EOS_AntiCheatClient_*` export walk + the deferred `PollStatus` loop |
| [`BAN_PIPELINE_WALKTHROUGH.md`](BAN_PIPELINE_WALKTHROUGH.md) | End-to-end trace of a single ban event — client signal → service → telemetry → backend verdict → kick / queue |

## Launcher `a.dll`

| File | What it covers |
|-|-|
| [`ADLL_FRIDA_PLAYBOOK.md`](ADLL_FRIDA_PLAYBOOK.md) | Frida hook scripts for the 5 named exports + the 3 VMP trap trampolines |
| [`ADLL_NAMEDOBJ_INVENTORY.md`](ADLL_NAMEDOBJ_INVENTORY.md) | Every named kernel object `a.dll` touches during pre-flight |
| [`DRMP_DOSSIER.md`](DRMP_DOSSIER.md) | The `.data` payload (34 MB) — a custom VM bytecode blob, not Oodle |

## TLS pinning

| File | What it covers |
|-|-|
| [`TLS_PIN_HARNESS.md`](TLS_PIN_HARNESS.md) | Standalone harness to walk the pin check |
| [`TLS_PIN_HARNESS_CONSOLIDATED.md`](TLS_PIN_HARNESS_CONSOLIDATED.md) | Consolidated harness + call-site map |
| [`CT_RETRY_DELTA.md`](CT_RETRY_DELTA.md) | Retry behaviour deltas observed across pin + CT handshake |

## Epic adjacent surface

| File | What it covers |
|-|-|
| [`EPIC_ADJACENT_SURFACES.md`](EPIC_ADJACENT_SURFACES.md) | Epic services whose health matters to EAC's trust path |
| [`EPIC_AI_SURFACE.md`](EPIC_AI_SURFACE.md) | Where Epic has active ML/AI (matchmaking, replay, text moderation) that touches the AC stack |
| [`EPIC_IDENTITY_PLANES.md`](EPIC_IDENTITY_PLANES.md) | Account / device / session identity planes + how EAC consumes each |
| [`EPIC_INFRA_INVENTORY.md`](EPIC_INFRA_INVENTORY.md) | Known infra hosts, regions, DNS shape |
| [`EPIC_SRE_CATALOG.md`](EPIC_SRE_CATALOG.md) | SRE services the stack depends on + their failure modes |
| [`OKTA_CLIENTID_CATALOG.md`](OKTA_CLIENTID_CATALOG.md) | Okta client IDs that show up in the Epic auth path |
| [`ULP_WORKFORCE_AUDIT.md`](ULP_WORKFORCE_AUDIT.md) | User / workforce identity leakage audit from the telemetry replay |
| [`ACCREDIBLE_FAVICON_PIVOT.md`](ACCREDIBLE_FAVICON_PIVOT.md) | Favicon-based host pivot over the adjacent cert surface |
| [`ACTUATOR_REVERIFY_ADDENDUM.md`](ACTUATOR_REVERIFY_ADDENDUM.md) | Reverification notes after an actuator probe drift |
| [`ARGO_SERVICE_TAXONOMY.md`](ARGO_SERVICE_TAXONOMY.md) | ArgoCD service taxonomy visible from the client surface |

## FAB / content

| File | What it covers |
|-|-|
| [`FAB_DNS_DEAD_REPORT.md`](FAB_DNS_DEAD_REPORT.md) | Dead-DNS observations in the FAB plane |
| [`FAB_LIVE12_AUTH_INVENTORY.md`](FAB_LIVE12_AUTH_INVENTORY.md) | Live-12 auth surface inventory |
| [`FAB_WS_CORS_PROBE.md`](FAB_WS_CORS_PROBE.md) | WebSocket + CORS probe results across FAB |
| [`OL_ZONE_ENUMERATION.md`](OL_ZONE_ENUMERATION.md) | OpenLights zone enumeration from the chat/presence surface |
| [`CREDENTIALDIRECTORY_FINGERPRINT.md`](CREDENTIALDIRECTORY_FINGERPRINT.md) | CredentialDirectory server fingerprinting |
| [`CREDENTIAL_SIBLING_FINGERPRINT.md`](CREDENTIAL_SIBLING_FINGERPRINT.md) | Sibling-host fingerprinting across the credential service pool |

## Meta

| File | What it covers |
|-|-|
| [`EAC_RESEARCH_ARC.md`](EAC_RESEARCH_ARC.md) | The arc the research followed in this cycle — what was pulled first, what was left for last |
| [`EAC_HANDBOOK_HONEST_GAPS.md`](EAC_HANDBOOK_HONEST_GAPS.md) | What we don't know yet, what needs another pull, what needs server-side cooperation |
| [`EAC_HANDBOOK_MASTER_INDEX.md`](EAC_HANDBOOK_MASTER_INDEX.md) | Master index across the handbook family |
