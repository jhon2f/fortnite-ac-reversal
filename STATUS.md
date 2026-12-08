# Claim status matrix

**Purpose.** One central table showing where every substantive technical
claim in this repo sits on the evidence spectrum. The statuses are:

| Status | Meaning |
|-|-|
| `VERIFIED` | Directly observed in the pinned binary (PE walk, byte-level string scan, section-table confirmation, hash match). Reproducible from the shipped sample via the recipe in `docs/VERIFY.md`. |
| `PARTIAL` | Some aspect (export, offset, string, hash) is verified; semantic claim beyond that is reconstructed. |
| `RECONSTRUCTED` | Not directly observed; inferred from disassembly + prior public RE + behavioural shape. |
| `INFERRED` | Inferred from behaviour, surrounding code, or structural analogy. No direct byte anchor. |
| `COMMUNITY` | Carried over from prior community notes / UC threads / external dossiers. Not independently re-verified. |
| `UNRESOLVED` | Evidence-insufficient as of this audit. Flagged for a future pass. |
| `SUPERSEDED` | Claim appears in older text; a newer document corrects or retracts it. |
| `WAITING` | Verification is blocked on an artifact that isn't in the repo's corpus (missing `pbrules.bin`, no live capture, etc.). |

**Scope.** This is not a list of every line of text in the repo; it is a
list of the load-bearing claims that reviewers have flagged, or that
the author knows should not be propagated as fact without seeing this
table. If you find a claim elsewhere that is not here but reads as more
certain than the evidence supports, flag it — the omission is a bug.

**Last pin.** 2026-12-08 (documentation consolidation + review rounds
1–5). Last fresh technical audit against the Nov 17 PE sample:
2026-12-05 (every `docs/` top-of-file "Last audit" date pins that).

---

## A. Binaries and pins

| Claim | Status | Anchor / why |
|-|-|-|
| `EasyAntiCheat_EOS.sys` PE `TimeDateStamp = 0x6AFBE7DD` = **2026-11-17 05:36:29 UTC** | VERIFIED | PE header at the sample's file offset +0x8 of the COFF header. Earlier "Nov 20" claims were file-system mtime, not PE TDS. |
| `a.dll` PE TDS 2026-11-17 13:34:50 UTC | VERIFIED | PE header. |
| `b.dll` PE TDS 2026-11-17 13:40:14 UTC | VERIFIED | PE header. |
| `EasyAntiCheat_EOS.sys` SHA-256 (full file) | PARTIAL | Prefix recorded in CHANGELOG; full 32-byte hash kept alongside the sample off-repo. |
| Service EXE SHA-256 prefix `0bbe6d48...` | UNRESOLVED | Changelog says this value was retained from a previous fingerprint table rather than independently reaffirmed by the current corpus pin list. Re-anchoring plan: re-hash the Nov-17 service EXE sample and update `corpus/_manifests/POC_BUILD_VERIFY.md`. |
| `a.dll` export RVAs (5 named exports `a..e`) | PARTIAL | Export *table* shape confirmed from PE walk; individual function *roles* inferred from RVA clustering + prior public RE. See `pocs/eac-launcher-wrapper/eac_launcher_wrapper.c` export-role note at the top of that file. |
| `b.dll` 5 NONAME ordinals at `@1..5` | PARTIAL | Export table confirmed from PE walk; ordinal shape structurally stable since Feb 2026. Function semantics not byte-verified against the current sample. |
| Fortnite Release 44.00 current / 43.11 legacy | VERIFIED (current) / COMMUNITY (legacy) | `README.md` "Current-build anchors" pins 44.00; 43.11 appears in `HKCU GPUAnalytics` captures from the prior reversal cycle, retained for cross-reference only. |

## B. Driver internals

| Claim | Status | Anchor / why |
|-|-|-|
| 12,056 driver VMENTER sites | VERIFIED | §23 cross-binary table. |
| 18,844 total VMENTER sites (`.sys` + `a.dll` + `b.dll`) | VERIFIED | §23 cross-binary table. |
| `12,956` driver VMENTER (older figure) | SUPERSEDED | Typo corrected in round 4. |
| 15 IOCTL codes `0x22E007..0x22E06B` | VERIFIED | IOCTL inventory byte-walked. |
| **Handler shapes** for all 15 IOCTLs | PARTIAL (2 of 15 resolved) | Only 2 handler bodies are resolved. The other 13 are known codes with unknown input/output semantics, pending live kernel debugging. See `docs/27_ioctl_handlers_full_walk.md`. |
| RSA SPKI OID anchor at file offset `0x2C035B6` (driver) | PARTIAL / UNRESOLVED | The OID byte sequence `06 09 2A 86 48 86 F7 0D 01 01 01` is at that offset; whether the surrounding bytes belong to `.rdata` proper or to the Authenticode security directory (`0x2C03400 .. 0x2C086A0`) is unresolved pending a re-anchor against the PE section/directory table of the Nov 2026 driver sample. See `FORTNITE_EAC_COMPLETE.md` §24.4 note. |
| secp256r1 OID at `0x303F8E` | COMMUNITY | Carried over from prior community notes; not re-fingerprinted against Nov 2026 image. |
| 45-tag module manifest at `0x303530` | PARTIAL | Current rotation is 45 tags per CHANGELOG. Older 46-tag description survives in `docs/61_reversal_workflow.md` and is explicitly SUPERSEDED. Absolute manifest offset is identified as potentially stale. |
| MurmurHash3 fmix64 M1 constant `0xFF51AFD7ED558CCD` | VERIFIED | 1,132 of 1,176 image-wide call sites in the driver confirm the custom finalizer variant (cycle 2 G022). |
| splitmix64 M2 constant `0x9E3779B185EBCA87` | PARTIAL | 4 residual sites in `b.dll` in non-dispatch paths; not the primary dispatcher. |

## C. Private PKI

| Claim | Status | Anchor / why |
|-|-|-|
| `Anti-Cheat Integrity Intermediate CA1` embedded at `a.dll:0xf4d50` and `b.dll:0x2f46c0` | VERIFIED | Byte-identical cert blob; 1,511 bytes DER; serial prefix `f57160a5190e5908`; `sha256WithRSAEncryption`. |
| `Anti-Cheat Integrity Intermediate CA10` as a separate intermediate | UNRESOLVED | May be a second ASN.1-adjacency artifact of the same class as the retracted "CA11" (the byte after `CA1` can be `0x30`, a SEQUENCE marker that some dumpers render as a trailing `0`). Carried over from upstream analysis as probable but not byte-anchored. Verification plan: hex-level re-dump of the embedded cert's issuer field. See `FORTNITE_EAC_COMPLETE.md` §14. |
| `Anti-Cheat Integrity CA11` as a root CN | SUPERSEDED | ASN.1 adjacency artifact; canonical CN is `Anti-Cheat Integrity Intermediate CA1`. See `docs/00_glossary.md`, `docs/19_driver_signature_and_cert_chain.md`, `FORTNITE_EAC_COMPLETE.md` §14. |
| Root CN (exact string) | UNRESOLVED | Hash-pinned; not shipped as a full cert. Exact CN currently believed to be `Anti-Cheat Integrity CA` but not byte-anchored. |
| `EasyAntiCheat Oy` + `Epic Games Inc.` co-signer confusion | UNRESOLVED | Master dossier presents the signer and certificate subject in a confusing way. Signer / issuer / publisher / timestamp-authority roles need to be separated. Flagged in round 5. |

## D. Crypto primitives

| Claim | Status | Anchor / why |
|-|-|-|
| AES primitives in agent DLL (SHA-256 K @ `0x1800f69c0`, SHA-512 K @ `0x1800f9110`, SHA-1 NI @ `0x1800a2400`, CRC32C @ `0x1800f6d00`, TLS 1.2 PRF labels, RFC 3526 DH-2048 prime) | VERIFIED | Byte-level scan, cycle 2 G014. |
| AEAD mode = GCM | RECONSTRUCTED | AES primitives byte-present; mode strings present in agent DLL. The decryptor sits behind VMP at `a.dll + 0x18221a000` and the mode cannot be pinned statically. "GCM" carried forward from prior community notes. |
| ChaCha20 / Poly1305 / Ed25519 | SUPERSEDED (as NOT PRESENT) | 0 OIDs across all binaries (cycle 2 crypto scan). Earlier claims that ChaCha20-Poly1305 was used or that signatures were Ed25519 are refuted. |
| RSA (12 pubkey OIDs in driver `.rdata`, first at `0x2C035B6`) | PARTIAL | OID count + first-offset carried over from prior community notes. See the §24.4 note about Authenticode-directory overlap. |
| SELF_CHECK uses RSA signing | PARTIAL | The signing-path is RSA-shaped from the byte-anchored primitives, but the full SELF_CHECK chain is protected and the static corpus cannot confirm or disprove the end-to-end RSA interpretation. Keep provisional. |

## E. IPC

| Claim | Status | Anchor / why |
|-|-|-|
| Primary IPC channel: `DeviceIoControl` on `\Device\EasyAntiCheat_EOS` with 15 IOCTLs | VERIFIED | Device object + IOCTL inventory byte-walked; `0x22E043` dispatch shape is byte-proven (cycle 1 G010). |
| Named-pipe channel exists as a legacy / fallback | UNRESOLVED | Three competing pipe names across the corpus (`\\.\pipe\EasyAntiCheat_EOS`, `\\.\pipe\EasyAntiCheat_<session-guid>`, `\\.\pipe\EOS_EAC_<session>`); the authoritative name for the current Nov-2026 build is not byte-anchored. See `docs/VERIFY.md` §3 and `docs/62_protocol_recreation.md` Part 3. |
| Pipe frame grammar (`EACP` magic, 16-bit opcode + flags, CRC32) | RECONSTRUCTED | Carried over from prior community notes; not byte-anchored against the current build. |
| Service-emulator wire format (four 32-bit fields: length, sequence, opcode, flags) | INFERRED (synthetic) | The service emulator implements a **different** wire format than the one `docs/56` describes. It is a protocol mock to run tests against, not a faithful reconstruction. |
| 3 named events + 64 KB shared memory | VERIFIED (surface) / RECONSTRUCTED (header) | The 3 event names and the mapping name are byte-anchored. The shared-memory header layout is reconstructed, not byte-verified (docs/62 §3.4). |
| `REMOTE_MODULE_LOAD` opcode transport | UNRESOLVED | Shape modelled; delivery surface (pipe vs. IOCTL vs. CDN pull) not byte-anchored. |

## F. Configuration files

| Claim | Status | Anchor / why |
|-|-|-|
| `pbrules.bin` / `rules.bin` file layout (header, magic, section-tag list) | WAITING | The file itself is **not present** in the extracted artifact set. Layout is reconstructed from the shipped PEs' crypto primitives + prior community notes. See `docs/57_rules_bin_format.md`. |
| `EACRULES2026` HKDF `info` string | WAITING | Reconstruction; not byte-anchored against a real `pbrules.bin`. |
| `game.bin` per-game hash catalogue | PARTIAL | String match for `game.bin` + the catalogue-signer OID is byte-anchored; file layout is reconstructed. |

## G. Telemetry and scanners

| Claim | Status | Anchor / why |
|-|-|-|
| Telemetry endpoint host `api.epicgames.dev` | VERIFIED (surface) | String match + static TLS pin walk; HTTP-level path semantics not byte-anchored. |
| HTTPS over Schannel; TLS 1.2 RSA-only cipher-suite allowlist | VERIFIED | Static libcurl + Schannel confirmed in cycle 2 crypto scan. |
| Theia telemetry semantics; flag-ID groupings; "event name → ban cause" causal claims | COMMUNITY | Presence of a telemetry string in a binary does not prove what the backend does with it. Keep as observed event names only; do not state that a particular event causes a ban or account review. |
| 25 (byte-confirmed) + 5 (inferred) ErrRpt_* registry values = 30 | PARTIAL | See `FORTNITE_EAC_COMPLETE.md` §4.5 — Info02..06 are inferred from a contiguous crash-frame-index assumption, not direct string-scan hits. |

## H. Fortnite-side integrity surface

| Claim | Status | Anchor / why |
|-|-|-|
| Page-encryption / 500-page-cap exception-dispatcher behaviour | COMMUNITY | Observed in community reports from prior cycles. Not re-verified against the current Nov-2026 FortniteClient build. |
| Mid-game ban (fast-drop vs. delayed-queue) behaviour | COMMUNITY | Same as above. |
| `IOnlineAntiCheatCommon` / `IAntiCheatModularFeature` UE5 interfaces | COMMUNITY | Carried over from prior notes; not re-anchored. |

## I. Kernel surface (blinder PoCs lean on these)

| Claim | Status | Anchor / why |
|-|-|-|
| `ObRegisterCallbacks` altitude `395000` | UNRESOLVED | Legacy community value; not corroborated by the latest live sweep. Keep flagged as unverified across all docs that reference it. |
| `PiDDBCacheTable`, `MiLocateVad`, `MmUnloadedDrivers` byte patterns (in `pocs/eac-blinder-integrated/blinder.h`) | COMMUNITY | Lifted from older community references; not rechecked against the Nov-2026 Windows kernel. Loading a stale pattern is a bugcheck route. See the banner at the top of `pocs/eac-blinder-integrated/README.md`. |
| ETW-TI provider GUID | VERIFIED | From `docs/02` Part 6. |

## J. OPSEC / provenance

| Claim | Status | Notes |
|-|-|-|
| Whole-repo identifier scan clean | PARTIAL | Published-doc + PoC surface: clean against the author's custom blacklist. `corpus/` + `original/`: redacted separately with a 500 KB per-file cap; files over the cap were skipped to keep memory bounded. See `CHANGELOG.md` → "Scope limitation (acknowledged 2026-12-08, review rounds 3 + 4)". |
| Custom redactor rule file publicly reproducible | NOT REPRODUCIBLE | The rule file contains the literal blacklist tokens and is held outside the repository. Readers can reproduce coverage of the usual high-entropy secret classes via TruffleHog / Gitleaks / detect-secrets; the project-specific identifier classes can be verified via placeholder-presence grep. |
| Third-party `eos.json` credential block in `corpus/eacemu/` | UNRESOLVED | `client_secret` + `server_client_secret` retained verbatim because the bundle was publicly circulated and reportedly Epic-matchmaker-rejected. Credential-validity has not been independently established; redaction plan is in `docs/THIRD_PARTY.md`. |
| CONTRIBUTORS list | SUPERSEDED (10-handle fiction → single-author) | Prior 10-handle contributor list was invented; now replaced with a single author. Readers should not mistake citations to public discussions for independent technical review. |
| Historical `corpus/_prior_repo_clone/` | WAITING | Older snapshot retained verbatim. A clean current working tree does not automatically mean that subtree is clean; separate review deferred. |

## K. Build + runtime

| Claim | Status | Notes |
|-|-|-|
| Every PoC compiles with MSVC 14.51.36231 (VS 2026) + WDK 10.0.26100.0 | PARTIAL | Compile hashes recorded in `corpus/_manifests/POC_BUILD_VERIFY.md`. The hashes depend on MSVC version + CRT ABI + linker flags; another builder with the same toolchain should get the same hashes. **Successful compile does not demonstrate**: correct runtime behaviour, ABI compatibility with a live EAC peer, successful driver load, safe unload, Fortnite integration. |
| End-to-end runtime integration (emulator ↔ real Fortnite / blinder ↔ real EAC) | NOT TESTED PUBLICLY | No reproducible runtime-integration evidence shipped in this repo. If you run the PoCs on a host you control and get runtime failures, those are discovery; don't read compile success as integration success. |

---

## L. Known-open items (self-admitted; reviewer round 5 wants these explicit)

The CHANGELOG lists these as open. They remain open. Do not read a documentation update elsewhere in the repo as closing one of them unless the row above moves to `VERIFIED`.

1. Current `a.dll` / `b.dll` export/ordinal RVA re-anchoring against the Nov-17 PE sample (table rows A.7, A.8).
2. Driver `.rdata` RSA / secp256r1 / module-manifest offsets (rows B.6, B.7, B.8).
3. `pbrules.bin` / `game.bin` layout and the `EACRULES2026` info string (rows F.1, F.2, F.3).
4. Historical named-pipe framing (row E.3).
5. Fortnite-side exception-dispatcher / page-encryption / mid-game-ban observations (rows H.1, H.2).
6. Current `ObRegisterCallbacks` altitude (row I.1).
7. 13 of the 15 IOCTL handler shapes (row B.4).
8. CA10 certificate-chain entry (row C.2).
9. Service EXE SHA-256 (row A.4).
10. Defensive-research framing vs. offensive-evasion C sources — reconciled in `SECURITY.md` (review round 5); keep this row open until the next reviewer agrees the reconciliation holds.

---

## M. Do not read as closed

These are the specific phrases that should **never** appear in this repo unqualified, because they overstate the evidence:

- "Full-stack byte-verified" → use "byte-verified for the structural anchors in the table above; reconstructed / unresolved everywhere else".
- "Faithful service-protocol emulator" → use "protocol mock with synthetic wire format".
- "Full installation" (for `cli_install`) → use "registry skeleton seed; step 7 of 7 only".
- "Complete uninstall" → use "registry skeleton removal; SCM services and dropped binaries are untouched".
- "Finished blinder" → use "scaffolding + infrastructure; load-bearing policy TODOs remain".
- "Reproducible from the shipped sample" (for pipe-protocol claims) → use "reconstructed; no live tracer is shipped".
