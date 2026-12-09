# fortnite-ac-reversal

Reverse engineering of Fortnite's EasyAntiCheat-EOS stack — the driver,
the manually-mapped agent, the launcher DLL, the service, the EOS SDK
integration, the Fortnite integrity layer, and the HWID + telemetry
surfaces the ban decision reads from. Dec 2026 build pass, pinned
against the shipped sample (Dec-7 driver + a.dll + b.dll; Nov-23
service 1.6.0). Byte-level delta against the Nov-17 sample lives in
[`docs/64_dec_2026_update_delta.md`](docs/64_dec_2026_update_delta.md).

> **Evidence spectrum.** Some claims in this repo are **byte-verified**
> (structural PE walk, byte-level string scan, section-table confirmation
> on the pinned sample). Others are **reconstructed** (disassembly +
> prior public RE), **inferred** (behaviour, structural analogy, no
> direct byte anchor), **community** (carried over from prior public
> notes and not independently re-verified), or **unresolved** (flagged
> for a future pass; evidence insufficient as of this audit). **The
> status of every load-bearing claim lives in
> [`STATUS.md`](STATUS.md) — read that before citing anything here as
> fact.** Treat "byte-verified" as a per-row property, not a repo-wide
> property; the full-stack phrasing on prior drafts of this README was
> too strong for the evidence.

> **Project framing (honest).** This is **offensive** anti-cheat research:
> teardown of EAC internals plus proof-of-concept emulators, blinders, and
> response-fakers that implement real evasion primitives (DKOM self-hide,
> kernel-callback neutering, telemetry suppression, forensic-channel
> scrubbing). Prior drafts of the per-PoC READMEs used a "defensive /
> interop RE" framing inherited from the upstream research corpus — the
> C sources under `pocs/eac-blinder-integrated/` (`response_faker.c`,
> `dkom_hide.c`, `nt_hooks.c`, `forensic_scrub.c`) implement evasion, not
> defense. If the defensive-framing language appears in a sub-README, read
> it as inaccurate residual phrasing; the project as it stands is a
> working-set of offensive primitives whose integration layer is explicitly
> incomplete (see each PoC's status banner). The one wall is content that
> would serve an active credential-theft or in-market commercial cheat
> pipeline; no live creds, no license-check scaffolding, no account-takeover
> helpers are in-scope.

**Last pin:** 2026-12-09 (Dec-7 EAC update — static byte-diff pass; see
`docs/64`). Prior pin 2026-12-08 was documentation consolidation +
review-round fixes against the Nov-17 sample; the last fresh technical
audit against that sample was 2026-12-05.

**Current sample set (Dec pin):**
- Driver `EasyAntiCheat_EOS.sys` TimeDateStamp `0x6B16DF11` = **2026-12-07 07:05:53 UTC** (SHA-256 prefix `3a2527b3…`, 46,965,920 B).
- `a.dll` TDS `0x6B16EC65` = 2026-12-07 08:05:57 UTC (SHA prefix `6f8514ad…`).
- `b.dll` TDS `0x6B16EC05` = 2026-12-07 08:04:21 UTC (SHA prefix `f4a01cb1…`).
- Service EXE TDS `0x6B03D856` = 2026-11-23 06:08:22 UTC (**version 1.6.0**, SHA prefix `8f4a4434…`).

Fortnite client signed 2026-11-26 (unchanged — client is not part of the Dec drop).
Full per-file diary: [`CHANGELOG.md`](CHANGELOG.md). Claim-status matrix: [`STATUS.md`](STATUS.md).

```
      driver  (.sys, 47 MB, VMP 3.x, driver VMENTER census pending for
              Dec pin — Nov was 12,056 driver / 18,844 cross-binary total)
         │
         │  NtDeviceIoControl / 15 IOCTLs 0x22E007 – 0x22E06B
         │
      service EXE  ──┐
         │           │  primary channel: DeviceIoControl on \Device\EasyAntiCheat_EOS
         │           │  (15 IOCTLs 0x22E007..0x22E06B — byte-verified)
         │           │  legacy / fallback: named pipe at \\.\pipe\EasyAntiCheat_EOS
         │           │  (current-sample reverification pending — see docs/56)
         │           │  3 named events, 64 KB shared memory
         │           │  framing: AES-GCM + RSA session signing (structurally
         │           │  confirmed; exact AEAD mode and pipe-name variant are
         │           │  still being reverified against the Nov 2026 build)
      launcher DLL  (a.dll, 36 MB, 5 named exports a..e)
         │
         │  manual-map into the game process
         ▼
      agent  (b.dll, 24 MB, 0 static imports, 106 direct syscalls)
         │
         │  per-tick scans → REPORT_* opcodes → telemetry channel
         ▼
      api.epicgames.dev  ───► verdict pipeline ───► kick / queue / HWID ban
```

The game process reads the agent through a trust path anchored at
`Anti-Cheat Integrity Intermediate CA1` (private PKI, Epic-owned —
the once-widely-cited `CA11` label is an ASN.1 adjacency artifact,
not a real CA name; see the Nov 2026 "Corrected from prior public
docs" block below for the full correction). A per-build `game.bin`
catalogue sits under that trust path, and `rules.bin` appears to be
AES-GCM + RSA-signed based on the pbrules section-tag inventory in
master dossier §15.4 — the full header / magic / signature-length
decode is in `docs/57_rules_bin_format.md` with explicit callouts
where the current-sample bytes are not yet in the extracted artifact
set. Treat the rules-file crypto description as structurally
confirmed (AES-GCM + RSA) and byte-pinned-on-sections only; the
outer header is still inferred.

---

## What do you want to do?

| I want to… | Start here | Then |
|-|-|-|
| **See what every file in the repo is for** | [`FORTNITE_EAC_COMPLETE.md`](FORTNITE_EAC_COMPLETE.md) — the master dossier | [`docs/README.md`](docs/README.md) + [`research/README.md`](research/README.md) |
| **Emulate real hardware** (CPUID, SMBIOS, ACPI, EDID, TPM, PCIe DSN, disk / MAC, firmware) | [`docs/42_hwid_fingerprinting.md`](docs/42_hwid_fingerprinting.md) | [`docs/analysis/01-desire-market-emulator.md`](docs/analysis/01-desire-market-emulator.md) — real `spoof.sys` deep dive |
| **Bypass a ban / dodge a ban wave** | [`docs/58_cleaner_ban_traces.md`](docs/58_cleaner_ban_traces.md) + [`docs/42_hwid_fingerprinting.md`](docs/42_hwid_fingerprinting.md) | TPM clear + HWID rotation + BYOVD catalog in `42_` Part 2, full forensic-scrub walkthrough in `corpus/root_extra/BYOVD_LOADER_FORENSIC_SCRUB_STAGES.md` |
| **Remove every on-disk trace EAC / Windows leaves** | [`docs/58_cleaner_ban_traces.md`](docs/58_cleaner_ban_traces.md) | Prefetch, Amcache, Shimcache, BAM, MUICache, SRUM, USN, VSS, WER, Timeline, Shellbags, Thumbcache, UserAssist, DPAPI, LSA, DriverStore, NTFS low-level, kernel dumps |
| **Emulate EAC on-host (service + launcher + agent stubs)** | [`docs/60_eac_emulation_reality.md`](docs/60_eac_emulation_reality.md) | [`pocs/eac-emu-stub/`](pocs/eac-emu-stub/) + [`pocs/eac-service-emu/`](pocs/eac-service-emu/) + [`pocs/eac-launcher-wrapper/`](pocs/eac-launcher-wrapper/) |
| **Blind the EAC kernel driver** (local ban suppression) | [`pocs/eac-kernel-blinder/`](pocs/eac-kernel-blinder/) | [`pocs/eac-blinder-integrated/`](pocs/eac-blinder-integrated/) — loader-integrated v0.3 with response faker |
| **Build a kernel / HV / SMM / UEFI / DMA / kmbox / GPU cheat** | [`docs/59_cheat_architectures.md`](docs/59_cheat_architectures.md) | BYOVD catalog in `42_` Part 2, hypervisor + EPT patterns in `59_` Part 3, DMA + MemProcFS in `59_` Part 5 |
| **Reverse the driver byte-by-byte** | [`docs/10_architecture_overview.md`](docs/10_architecture_overview.md) Part 2 | `corpus/devirt_chains/driver/` — 8,406 per-handler VMProtect chain dumps |
| **Reverse the user-mode agent (`b.dll`)** | [`docs/30_usermode_module_layout.md`](docs/30_usermode_module_layout.md) Part 2 | `corpus/devirt_chains/bdll/` — 4,741 chain dumps |
| **Understand the pipe protocol / `rules.bin` / `game.bin`** | [`docs/56_pipe_protocol.md`](docs/56_pipe_protocol.md) + [`docs/57_rules_bin_format.md`](docs/57_rules_bin_format.md) | [`docs/62_protocol_recreation.md`](docs/62_protocol_recreation.md) — recreate-level dossier |
| **Defeat VMProtect 3.x in the binaries** | [`docs/49_vmp_themida_coverage_map.md`](docs/49_vmp_themida_coverage_map.md) | NoVmp + VTIL + unicorn fallback, `corpus/extract/` has 910 extraction scripts |
| **Fortnite-specific integrity** (UE5, server-authoritative, UEFN, FNCS, cross-play, replay) | [`docs/38_ue5_antitamper_integration.md`](docs/38_ue5_antitamper_integration.md) | — |
| **Read third-party reversal corpora** | [`external_research/README.md`](external_research/README.md) | hendev75 Linux-Proton kcore class + hd2mem VBS toggle + eac-eos-UC independent toolchain |
| **Mirror EAC's detection logic (defender side)** | [`docs/59_cheat_architectures.md`](docs/59_cheat_architectures.md) | [`docs/30_usermode_module_layout.md`](docs/30_usermode_module_layout.md) Part 2 — every scanner + telemetry event |
| **Build a Fortnite private server / EOS backend** | [`docs/60_eac_emulation_reality.md`](docs/60_eac_emulation_reality.md) Part 4 | [`docs/analysis/02-uc-linux-proxy-emulator.md`](docs/analysis/02-uc-linux-proxy-emulator.md) |
| **Reproduce the reversal from scratch** | [`docs/61_reversal_workflow.md`](docs/61_reversal_workflow.md) | [`docs/53_external_research_index_and_mcp_re_tooling.md`](docs/53_external_research_index_and_mcp_re_tooling.md) |
| **Read the raw plain-text teardown** | [`original/fortnite_anticheat_reversed_internals.txt`](original/fortnite_anticheat_reversed_internals.txt) | — |

---

## Repo layout

```
./
├── FORTNITE_EAC_COMPLETE.md    master dossier — every structural claim, one file, 113 KB
├── FORTNITE_EAC_RESEARCH_FINAL.txt   plain-text teardown companion
├── README.md                    this file
├── CHANGELOG.md                 per-file diary of every verified / rotated / corrected claim
├── CONTRIBUTORS.md              authorship + review credit
├── CITATION.cff                 citation metadata
├── LICENSE                      MIT
├── SECURITY.md                  disclosure policy + scope
├── TOOLS.md                     reproducibility manifest (exact tool versions)
├── docs/                        numbered reading order (see docs/README.md)
├── research/                    flat research notes by surface (see research/README.md)
├── pocs/                        five compilable PoCs (+ three helper kits)
├── external_research/           third-party corpora + public reversal references
├── original/                    the raw plain-text teardowns that seeded this pass
└── corpus/                      ~16 k files of per-handler chain dumps + dossiers + traces
```

The master dossier at the repo root is the single structural reference —
every claim in it is backed by either a byte offset in the shipped
sample, a live-capture artifact in `corpus/`, or an external reference
tagged `[verify]`. The numbered `docs/` tree and the flat `research/`
tree are two different presentations of the same evidence: `docs/` is
the reading order for someone picking the project up; `research/` is
the bench notebook.

---

## The numbered doc set

55 numbered docs under `docs/`. The glossary sits at `00_`; kernel surface
at `10_` – `29_`; user mode at `30_` – `39_`; backend + ban pipeline at
`40_` – `42_`; historical / references at `43_` – `49_`; Nov 2026
additions at `50_` – `55_`; protocol / rebuild / history at `56_` – `63_`.
Full range map and reading paths live in [`docs/README.md`](docs/README.md).

Headline docs for the reading path people land on most:

| # | Doc | What's in it |
|-|-|-|
| 00 | [glossary](docs/00_glossary.md) | Terms, layers, acronyms |
| 10 | [architecture overview](docs/10_architecture_overview.md) | Trust boundaries + runtime lifecycle; Part 2 is the full kernel-driver walkthrough (PE, DriverEntry, callbacks, IOCTLs, ETW-TI, VAD walker, 45-tag manifest, hash dispatch, minifilter) |
| 30 | [user-mode module layout](docs/30_usermode_module_layout.md) | Byte-pinned module tiering; Part 2 is the full user-mode agent walkthrough (scanners, env scans, trust model, pin check, severity, telemetry) |
| 41 | [ban taxonomy](docs/41_ban_taxonomy.md) | Flag families × severity × enforcement ladder × scoring |
| 42 | [HWID fingerprinting](docs/42_hwid_fingerprinting.md) | Collection + spoofing + clean-reset — all three sides |
| 56 | [pipe protocol](docs/56_pipe_protocol.md) | Frame format, opcodes, handshake, `REMOTE_MODULE_LOAD` |
| 57 | [rules.bin format](docs/57_rules_bin_format.md) | AES-GCM + RSA + per-section-tag decode |
| 58 | [cleaner & ban traces](docs/58_cleaner_ban_traces.md) | Every on-disk trace Windows + EAC leaves |
| 59 | [cheat architectures + detection](docs/59_cheat_architectures.md) | Kernel / HV / SMM / UEFI / DMA / kmbox / GPU — with real published exploits + BYOVD history |
| 60 | [EAC emulation reality](docs/60_eac_emulation_reality.md) | Live-server bypass reality (signature-chain analysis); three real emulator architectures compared |
| 61 | [reversal workflow](docs/61_reversal_workflow.md) | Day-by-day reversal plan, environment, tooling, verification checklist |
| 62 | [protocol recreation](docs/62_protocol_recreation.md) | Recreate-level dossier — export tables, IPC surface, `ErrRpt_*` schema, setup CLI, telemetry channels, PKI chain |
| 63 | [build timeline + history](docs/63_build_timeline_and_history.md) | Fortnite's BattlEye → dual-stack → EAC → EAC-EOS evolution 2017-present |

Plus three `docs/analysis/` write-ups covering the three live emulator
approaches (`desire_market`, UC Linux-proxy, in-process MCC bypass).

---

## PoCs — five compilable builds + three helper kits

All MSVC, Windows 11, C / C++17. Rebuild each against your toolchain
before trusting any claim.

| Dir | What | Rebuild status |
|-|-|-|
| [`pocs/eac-emu-stub/`](pocs/eac-emu-stub/) | Two separate stubs in one dir — `eac_emu_stub.def` for the EOS client-side anti-cheat interface (10 named EOS exports + 7 `NONAME` legacy EAC exports at ords 20–26) and `b_dll_ordinals.def` for the byte-verified `b.dll` replacement (5 `NONAME` exports at ords 1–5, matching the real agent's export-table layout for the Nov 20 2026 build) | MSVC 14.51.36231, 2026-12-06 |
| [`pocs/eac-service-emu/`](pocs/eac-service-emu/) | Service emulator — pipe server, 3 named events, 64 KB shared memory, `ErrRpt_*` seed, TPM stubs, setup CLI | MSVC 14.51.36231, 2026-12-06 |
| [`pocs/eac-launcher-wrapper/`](pocs/eac-launcher-wrapper/) | Launcher wrapper `a.dll` replacement — 5 named exports `a,b,c,d,e` at byte-verified RVAs | MSVC 14.51.36231, 2026-12-06 (`/MD` + `legacy_stdio_definitions.lib`) |
| [`pocs/eac-kernel-blinder/`](pocs/eac-kernel-blinder/) | Kernel driver that neuters the EAC driver's callback surface | MSVC 14.51.36231 + WDK 10.0.26100.0, 2026-12-06 |
| [`pocs/eac-blinder-integrated/`](pocs/eac-blinder-integrated/) | Loader-integrated blinder v0.3 with `response_faker` (local ban suppression) | MSVC 14.51.36231 + WDK 10.0.26100.0, 2026-12-06 |
| [`pocs/adll_namedobj/`](pocs/adll_namedobj/) | Decrypt kit for the launcher's named-object table | Py 3.11 |
| [`pocs/hash_dispatch/`](pocs/hash_dispatch/) | Call-site enumerator for the murmur fmix64 / splitmix64 dispatch sites | Py 3.11 |
| [`pocs/tls_pin/`](pocs/tls_pin/) | TLS pin static-xref harness + setup-wrapper caller walker | Py 3.11 |

None of these bypass server-side session signing — see
[`docs/60_eac_emulation_reality.md`](docs/60_eac_emulation_reality.md)
Part 2. The emulator track lets you run Fortnite against a stand-in
local EAC; the server will still refuse the handshake because
`game.bin` is signed by the private CA.

---

## Current-build anchors (byte-verified)

- Driver `EasyAntiCheat_EOS.sys` — TimeDateStamp `0x6AFBE7DD` = **2026-11-17 05:36:29 UTC**, SHA256 `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b`, 46,171,808 B
- `FortniteClient-Win64-Shipping_EAC_EOS.exe` — signed **2026-11-26**, SHA256 `ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b`
- Fortnite build — `++Fortnite+Release-44.00-CL-61084164` (UE5)
- Signing leaf — "Epic Games Inc." THP `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`, DigiCert G4 CodeSigning CA1 → DigiCert Trusted Root G4, HSM-backed EV, one key signs all six live Epic PEs
- Agent `b.dll` — 24,245,760 B, 0 static imports (manual-mapped), 5 unnamed ordinals
- Launcher `a.dll` — 36,403,128 B, 5 named exports `a,b,c,d,e`
- Service EXE — 32-bit PE32 WOW64 (`0x14C`), 1,041,336 B
- Hash-dispatch finalizer — MurmurHash3-style `0xFF51AFD7ED558CCD` (1,176 sites); legacy splitmix64 `0x9E3779B185EBCA87` retained at 4 sites in agent only
- Pipe AEAD — AES-GCM (no ChaCha). TLS 1.2 mbedTLS (dash-cipher naming). RSA session signing (no Ed25519).

Constants rotate per build. Always re-derive against your own pulled
binaries. The verification checklist in
[`docs/61_reversal_workflow.md`](docs/61_reversal_workflow.md) is the
list to lift locally.

---

## Nov 2026 EAC update — short changelog

**New:** launcher pre-flight error codes (`error_dtrace_enabled`,
`error_dotlocal`, `error_patched_boot_loader`,
`error_missing_secure_core_feature`, `error_unsupported_arm64`,
`error_win10_22h2_required`, `error_unrecognized_blacklisted_driver`,
`error_kernel_modified`, `error_driver_verifier_enabled`,
`error_case_sensitive_game_path`); tool blacklist (BattlEye, ACE-BASE,
EchoAC, Cheat Engine, Xenos Injector, HideToolz, WinDbg, LiveKD,
PCHunter64, PowerTool X64, CPU-Z, WinIO, RWDrv, WinPmem, WinDivert);
exploit-variant names `SMEP Bypass (B)` / `(C)`; EAC private PKI
`Anti-Cheat Integrity Intermediate CA1`; `game.bin` per-game hash
catalog; flag family `0x1Cxx` (environmental anomalies);
`REMOTE_MODULE_LOAD` pulling from
`modules-cdn.eac-prod.on.epicgames.com`;
`PsSetCreateProcessNotifyRoutineEx2` pre-creation veto on Win11 23H2+.

**Rotated:** hash finalizer splitmix64 → MurmurHash3; driver grew
40.2 MB → 46.2 MB; entry point `0x26F738` → `0x27C438`; monster section
grew ~6.5 MB; module manifest `0x2CE200` → `0x303530` (tag count 46 →
45, `IZ` removed); `ObRegisterCallbacks` altitude up from `"321000"`;
`DRIVER_LIST` IOCTL return shape expanded; all telemetry consolidated
to `api.epicgames.dev` (legacy `service.easyanticheat.net` = HTTP 410);
ban correlation cadence weekly → daily + near-realtime on severe
chains.

**Corrected from prior public docs:** service EXE hash was mislabeled
"driver"; Ed25519 → RSA (12 pubkey OIDs in `.rdata`, first at
`0x2C035B6`); ChaCha20-Poly1305 → AES-GCM; TLS 1.3 → TLS 1.2;
BoringSSL → mbedTLS; 34 MB blob is uncompressed VM bytecode, not Oodle;
agent uses manual-map not DllMain; "CA11" label is an ASN.1 adjacency
artifact (byte after `CA1` is `0x31` = SET-OF tag).

Full per-file diary: [`CHANGELOG.md`](CHANGELOG.md).

---

## Confidence tiers

- **Byte-verified** — architectural + behavioural + specific constants against the shipped Nov 20 2026 sample
- **Reconstructed from behaviour** — observed via live tracing, pipe captures, driver probing; "what it does" is correct, instruction sequences differ per build
- **Public RE** — carried over from prior public work, re-verified where possible against the current sample
- **`[verify]`** — external source, site-root anchored only, called out in-line

---

## Reproduction

Everything in this repo is reproducible from the shipped binaries.
You need:

- The pulled EAC install (`EasyAntiCheat_EOS.sys`, `.dll`, `.exe`, `a.dll`,
  cert bundle) matching the Nov 20 2026 pin above.
- Ghidra 12.2 Public or IDA Pro 9+.
- NoVmp (included in `corpus/tools/`) for the VMProtect pass.
- WDK 10.0.26100.0 + MSVC 14.51.36231 for the kernel PoCs.
- Python 3.11 for the extraction scripts in `corpus/extract/`.

Full tool versions, environment variables, and reproduction steps live
in [`TOOLS.md`](TOOLS.md). If a specific claim won't reproduce, open
an issue — the author will either fix the doc or drop the claim.

---

## Scope

Documentation of a reversal. The PoCs exist to let researchers reason
about the surface concretely — "the service wants X, the agent wants Y,
here's the smallest thing that answers both" — and to let defender-side
detection teams see the exact handshake an impostor has to fake.
Server-side session signing is intact; nothing in this repo breaks it,
and that fact is called out explicitly in `docs/60_eac_emulation_reality.md`.

Working cheats aren't shipped here. A complete byte-level map of what
the current EAC-on-Fortnite stack does and what each surface looks
like under the microscope — that is what this repo is.
