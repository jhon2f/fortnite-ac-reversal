# fortnite-ac-reversal

Byte-verified reverse engineering of Fortnite's full anti-cheat stack — EasyAntiCheat_EOS driver + agent + service, the Fortnite integrity layer on top, every HWID surface, every on-disk trace, every bypass path, and five compilable PoCs.

**Last audit:** 2026-12-06. Driver `EasyAntiCheat_EOS.sys` TimeDateStamp `0x6AFBE7DD` (2026-11-20). Fortnite client signed 2026-11-26. See [`CHANGELOG.md`](CHANGELOG.md).

---

## What do you want to do?

Pick your goal. The row points at the doc or directory that actually covers it.

| I want to… | Start here | Then |
|-|-|-|
| **Emulate real hardware** (CPUID, SMBIOS, ACPI, EDID, TPM, PCIe DSN, disk/MAC, firmware) | [`docs/11-hwid-spoofing.md`](docs/11-hwid-spoofing.md) | `docs/analysis/01-desire-market-emulator.md` (real spoof.sys deep dive) |
| **Bypass a ban / dodge a ban wave** | [`docs/10-cleaner-ban-traces.md`](docs/10-cleaner-ban-traces.md) + [`docs/11-hwid-spoofing.md`](docs/11-hwid-spoofing.md) | TPM clear + HWID rotation + BYOVD catalog in `11` Part 3; full 6-stage loader forensic-scrub walkthrough in [`corpus/root_extra/BYOVD_LOADER_FORENSIC_SCRUB_STAGES.md`](corpus/root_extra/BYOVD_LOADER_FORENSIC_SCRUB_STAGES.md) |
| **Remove every on-disk trace EAC/Windows leaves** | [`docs/10-cleaner-ban-traces.md`](docs/10-cleaner-ban-traces.md) | Prefetch, Amcache, Shimcache, BAM, MUICache, SRUM, USN, VSS, WER, Timeline, Shellbags, Thumbcache, UserAssist, DPAPI, LSA, DriverStore, NTFS low-level, kernel dumps |
| **Emulate EAC on-host (service + launcher + agent stubs)** | [`docs/13-eac-emulation.md`](docs/13-eac-emulation.md) | [`poc/eac-emu-stub/`](poc/eac-emu-stub/), [`poc/eac-service-emu/`](poc/eac-service-emu/), [`poc/eac-launcher-wrapper/`](poc/eac-launcher-wrapper/) |
| **Blind the EAC kernel driver** (local ban suppression) | [`poc/eac-kernel-blinder/`](poc/eac-kernel-blinder/) | [`poc/eac-blinder-integrated/`](poc/eac-blinder-integrated/) (loader-integrated v0.3 w/ response faker) |
| **Build a kernel/HV/SMM/UEFI/DMA/kmbox/GPU cheat** | [`docs/12-cheat-detection.md`](docs/12-cheat-detection.md) | Full BYOVD catalog in `11` Part 3, hypervisor + EPT patterns in `12` Part 3, DMA + MemProcFS in `12` Part 5 |
| **Reverse the driver byte-by-byte** | [`docs/02-kernel-driver.md`](docs/02-kernel-driver.md) | `corpus/devirt_chains/driver/` (8,406 per-handler VMProtect chain dumps), `corpus/dossiers/` (754 byte-verified research dossiers) |
| **Reverse the user-mode agent (`b.dll`)** | [`docs/04-user-mode-agent.md`](docs/04-user-mode-agent.md) | `corpus/devirt_chains/bdll/` (4,741 chain dumps), `corpus/devirt_chains/adll/` (627 for `a.dll`) |
| **Understand the pipe protocol / `rules.bin` / `game.bin`** | [`docs/05-pipe-protocol.md`](docs/05-pipe-protocol.md) + [`docs/06-rules-bin.md`](docs/06-rules-bin.md) | [`docs/15-protocol-recreation.md`](docs/15-protocol-recreation.md) (recreate-level dossier) |
| **Defeat VMProtect 3.x in the binaries** | [`docs/08-protection-stack.md`](docs/08-protection-stack.md) | NoVmp + VTIL + unicorn fallback; `corpus/extract/` has 910 extraction scripts |
| **Fortnite-specific integrity** (UE5, server-authoritative, UEFN, FNCS, cross-play, replay) | [`docs/07-fortnite-integrity.md`](docs/07-fortnite-integrity.md) | — |
| **New to the whole thing** | [`docs/00-current-build-notes.md`](docs/00-current-build-notes.md) → [`docs/14-workflow-and-checklist.md`](docs/14-workflow-and-checklist.md) | Core docs 02 → 09 in order |
| **Mirror EAC's detection logic (defender side)** | [`docs/12-cheat-detection.md`](docs/12-cheat-detection.md) | [`docs/04-user-mode-agent.md`](docs/04-user-mode-agent.md) (every scanner + telemetry event) |
| **Build a Fortnite private server / EOS backend** | [`docs/13-eac-emulation.md`](docs/13-eac-emulation.md) Part 4 | `docs/analysis/02-uc-linux-proxy-emulator.md` (full dual-side source analysis) |
| **Read the raw plain-text teardown** | [`original/fortnite_anticheat_reversed_internals.txt`](original/fortnite_anticheat_reversed_internals.txt) | — |

---

## Docs — 15 core + 3 analysis

Each doc is a complete reference for its category. Nothing scattered.

| # | Doc | What's in it |
|-|-|-|
| 00 | [current-build notes](docs/00-current-build-notes.md) | What's new vs historical; Fortnite's BattlEye → dual-stack → EAC-only timeline |
| 01 | [on-disk inventory](docs/01-on-disk-inventory.md) | Every file EAC + Fortnite ship, every path |
| 02 | [kernel driver](docs/02-kernel-driver.md) | `EasyAntiCheat_EOS.sys` complete teardown: RVAs, 45-tag manifest, 15 IOCTLs, ETW-TI, VAD walker, ObCallbacks, signature-DB |
| 03 | [user-mode launcher](docs/03-user-mode-launcher.md) | `EasyAntiCheat.exe` — spawn, inject, session token chain |
| 04 | [user-mode agent](docs/04-user-mode-agent.md) | `EasyAntiCheat_x64.dll` / `b.dll` — every scanner, telemetry endpoints, trust model, pin check, severity taxonomy |
| 05 | [pipe protocol](docs/05-pipe-protocol.md) | Frame format, opcodes, handshake, REMOTE_MODULE_LOAD |
| 06 | [rules.bin](docs/06-rules-bin.md) | File format, key derivation, every section type |
| 07 | [Fortnite integrity](docs/07-fortnite-integrity.md) | UE5 integration, server-authoritative movement/weapons/building, replay, UEFN Verse, FNCS, cross-play, mobile, cosmetics |
| 08 | [protection stack](docs/08-protection-stack.md) | VMProtect, custom VM, CFG flattening, anti-debug, anti-VM, anti-dump, IAT obfuscation |
| 09 | [EOS variant delta](docs/09-eos-variant.md) | What's different in `EasyAntiCheat_EOS.*` |
| 10 | [cleaner & ban traces](docs/10-cleaner-ban-traces.md) | Every on-disk trace Windows+EAC leaves; why cleaning doesn't beat HWID bans |
| 11 | [HWID spoofing](docs/11-hwid-spoofing.md) | Every hardware identifier + per-field spoofer mechanics + ETW-TI constraints + BYOVD catalog + spoof.sys deep dive |
| 12 | [cheat detection](docs/12-cheat-detection.md) | Kernel/HV/SMM/UEFI/DMA/kmbox/GPU cheat categories; real published exploits; BYOVD history |
| 13 | [EAC emulation](docs/13-eac-emulation.md) | Live-server bypass reality (signature-chain analysis); 3 real emulator architectures compared |
| 14 | [workflow & checklist](docs/14-workflow-and-checklist.md) | Day-by-day reversal plan, environment, tooling, verification checklist, audit of prior claims |
| 15 | [protocol recreation](docs/15-protocol-recreation.md) | Recreate-level dossier: export tables, IPC surface, `ErrRpt_*` schema, setup CLI, telemetry channels, PKI chain |

| # | Analysis | What |
|-|-|-|
| 00 | [index](docs/analysis/00-index.md) | Overview of the three approaches |
| 01 | [desire_market full emulator](docs/analysis/01-desire-market-emulator.md) | Self-provisioned EOS + bundled HWID `spoof.sys` deep dive |
| 02 | [UC Linux-proxy](docs/analysis/02-uc-linux-proxy-emulator.md) | Windows → Linux EOS/EAC proxy, full dual-side source |
| 03 | [MCC in-process bypass](docs/analysis/03-mcc-in-process-bypass.md) | Runtime RVA-patch on EOS integrity + XUID spoof, user-mode only |

---

## PoCs — five compilable builds

All MSVC, Windows 11, C/C++17.

| Dir | What | Build status (this session) |
|-|-|-|
| [`poc/eac-emu-stub/`](poc/eac-emu-stub/) | Drop-in `EasyAntiCheat_x64.dll` stub, 5-ordinal shape at byte-verified RVAs | rebuilt clean 2026-12-06 under MSVC 14.51.36231 — [`corpus/_manifests/POC_BUILD_VERIFY.md`](corpus/_manifests/POC_BUILD_VERIFY.md) |
| [`poc/eac-service-emu/`](poc/eac-service-emu/) | Service emulator — pipe server, 3 named events, 64 KB shared memory, `ErrRpt_*` seed, TPM stubs, setup CLI | rebuilt clean 2026-12-06 under MSVC 14.51.36231 |
| [`poc/eac-launcher-wrapper/`](poc/eac-launcher-wrapper/) | Launcher wrapper `a.dll` replacement — 5 named exports `a,b,c,d,e` at byte-verified RVAs | rebuilt clean 2026-12-06 under MSVC 14.51.36231 (build.bat now ships `/MD` + `legacy_stdio_definitions.lib`) |
| [`poc/eac-kernel-blinder/`](poc/eac-kernel-blinder/) | Standalone kernel driver that neuters the EAC driver's callback surface | rebuilt clean 2026-12-06 under MSVC 14.51.36231 + WDK 10.0.26100.0 (ob_callback.c now defines `PROCESS_VM_*` constants inline for kernel builds) |
| [`poc/eac-blinder-integrated/`](poc/eac-blinder-integrated/) | Loader-integrated blinder v0.3 w/ `response_faker` (local ban suppression); BSOD-0xE4 fix (defer to system thread); `.pdata` DataDirectory strip | rebuilt clean 2026-12-06 under MSVC 14.51.36231 + WDK 10.0.26100.0 |

Each `poc/*/` directory contains its own `build.bat` + source — rebuild against your toolchain to re-verify. None bypass server-side session signing — see [doc 13](docs/13-eac-emulation.md) Part 2.

---

## Corpus — the full research tree

Everything that produced the `docs/` tree lives under [`corpus/`](corpus/). ~16,000 files, ~7 GB. Byte-verified during cycles 1-3 (see `CHANGELOG.md` for per-file verification notes); OPSEC-scrubbed with the 15-literal blacklist, re-verified this session — see [`corpus/_manifests/OPSEC_VERIFY.md`](corpus/_manifests/OPSEC_VERIFY.md).

| Path | Count / Size | What |
|-|-|-|
| [`corpus/INDEX.md`](corpus/INDEX.md) | — | Top-level layout + per-subtree description |
| [`corpus/dossiers/`](corpus/dossiers/) | 754 .md | Root-level byte-verified dossiers (<25 MB each) |
| [`corpus/dossiers_big_split/`](corpus/dossiers_big_split/) | 30 chunks, 2.3 GB | Ten mega-dumps (driver chains 1.1 GB, bdll 540 MB, etc.) split at 90 MB |
| [`corpus/devirt_chains/driver/`](corpus/devirt_chains/driver/) | 8,406 .md | Per-handler VMProtect chain dumps for `EasyAntiCheat_EOS.sys` |
| [`corpus/devirt_chains/bdll/`](corpus/devirt_chains/bdll/) | 4,741 .md | Per-handler chain dumps for `b.dll` |
| [`corpus/devirt_chains/adll/`](corpus/devirt_chains/adll/) | 627 .md | Per-handler chain dumps for `a.dll` |
| [`corpus/devirt_traces/`](corpus/devirt_traces/) | 284 .json | Per-chain devirt-execution traces |
| [`corpus/extract/`](corpus/extract/) | 910 files, 21 MB | Extraction pipeline scripts + helper notes |
| [`corpus/dynamic_capture/`](corpus/dynamic_capture/) | 103 kits | Live-capture kits (WPR, WinDbg, PowerShell) |
| [`corpus/workflow_dossier/`](corpus/workflow_dossier/) | 19 .json | Workflow-agent structured findings |
| [`corpus/audit/`](corpus/audit/) | 21 | Audit-pipeline scripts + stale-finding outputs |
| [`corpus/runbook/`](corpus/runbook/) | 28 | Live-capture runbook recipes |
| [`corpus/tools/`](corpus/tools/) | 75 | Helper scripts + build notes |
| [`corpus/traces/`](corpus/traces/) | 25 | Text-extract trace outputs |
| [`corpus/binaries/`](corpus/binaries/) | 103 MB | Reference PEs (EOSSDK, launcher, service, usermode stub, eac_config) |
| [`corpus/binaries/extra/`](corpus/binaries/extra/) | 106 MB | Three variant EAC binaries direct-shipped (`EasyAntiCheat.packed_1.dll`, `EasyAntiCheat_EOS.dll`, `EasyAntiCheat_EOS.sys` — all <100 MB, no chunk split) |
| [`corpus/binaries/certs/`](corpus/binaries/certs/) | 2 .der | X.509 certs pulled from EAC binary bundle: `embedded_launcher_cert.der`, `epic_games_cert.der` |
| [`corpus/symbols/`](corpus/symbols/) | `securekernel.pdb` | Public MS symbol for SKCI resolution |
| [`corpus/sidecars/`](corpus/sidecars/) | 55 | Root-level JSON/YAML sidecars + notes |
| [`corpus/_folder_analysis_sections/`](corpus/_folder_analysis_sections/) | 8 | Folder-level analysis sections |
| [`corpus/more_ac/`](corpus/more_ac/) | 101 | Third-party community research (EAC-EOS analysis + hd2mem idea bypass) |
| [`corpus/_prior_repo_clone/`](corpus/_prior_repo_clone/) | 70 files, 1.2 MB | Verbatim snapshot of the `fortnite-ac-reversal-main/` nested clone from `eac/` |
| [`corpus/root_extra/`](corpus/root_extra/) | ~110 files | Loose research-root stragglers grouped by theme: `callbacks/` (7 .md), `svc/` (4 .md), `sections/` (2 .md), `live_sessions/` (2 .md), `network/` (1 .md), `driver_sig/` (4 .md), `misc/` (2 .md), `obj/` (11 build intermediates) + existing CSV/JSON/log inventories |
| [`corpus/_manifests/`](corpus/_manifests/) | 5 manifests | SHA256 + size tables for traces / tools / mega-dumps + in-session OPSEC verify + PoC build verify |
| [`corpus/traces_binary_split/`](corpus/traces_binary_split/) | 71 chunks, 6.4 GB | Raw `.etl`/`.pml`/`.pcap*`/`.cab` from `eac/traces/`, split into ≤95 MB chunks; `cat *.part*.bin` recombines originals |
| [`corpus/dossiers/EAC_LIVEDUMP_SUMMARY.md`](corpus/dossiers/EAC_LIVEDUMP_SUMMARY.md) | summary dossier | Analytic summary of `eac/traces/EAC_LiveDump.dmp` — raw bytes withdrawn after an API-key prefix byte-pattern was spotted inside a 95 MB chunk; summary carries every structural finding without the memory-residue risk |
| [`corpus/mega_dumps_xz/`](corpus/mega_dumps_xz/) | 10 `.md.xz`, 168 MB | Each mega-dump as a single xz-compressed file (largest 80 MB, under 100 MB limit); `xz -d` to reconstitute — parallel to the split-chunk form in `dossiers_big_split/` |
| [`corpus/tools_binary_split/`](corpus/tools_binary_split/) | 144 chunks, 798 MB | Raw vendor `.zip`/`.exe` from `eac/tools/` (WinDbg, Process Hacker, Sysinternals, HxD, IDA Freeware, HyperDbg, pe-sieve, NoVmp, MemProcFS, LiveKd, mal_unpack, etc.) |
| [`corpus/GITHUB_SIZE_LIMITED.md`](corpus/GITHUB_SIZE_LIMITED.md) | — | Documents what remains excluded (access-denied kernel dump + repo-size boundaries) + fetch recipes |

---

## Current-build anchors (byte-verified)

- Driver `EasyAntiCheat_EOS.sys` — TimeDateStamp `0x6AFBE7DD` = **2026-11-20 20:06:21 UTC**, SHA256 `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b`, 46,171,808 B
- `FortniteClient-Win64-Shipping_EAC_EOS.exe` — signed **2026-11-26**, SHA256 `ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b`
- Fortnite build — `++Fortnite+Release-43.11-CL-60803671` (UE5)
- Signing leaf — "Epic Games Inc." THP `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`, DigiCert G4 CodeSigning CA1 → DigiCert Trusted Root G4, HSM-backed EV, ONE key signs all 6 live Epic PEs
- Agent `b.dll` — 24,245,760 B, 0 static imports (manual-mapped), 5 unnamed ordinals
- Launcher `a.dll` — 36,403,128 B, 5 named exports `a,b,c,d,e`
- Service EXE — 32-bit PE32 WOW64 (`0x14C`), 1,041,336 B
- Hash-dispatch finalizer — rotated to MurmurHash3-style `0xFF51AFD7ED558CCD` (1176 sites); legacy splitmix64 `0x9E3779B185EBCA87` retained at 4 sites in agent only
- Pipe AEAD — AES-GCM (no ChaCha). TLS 1.2 mbedTLS (dash-cipher naming). RSA session signing (no Ed25519)

> Constants rotate per build. Always re-derive against your own pulled binaries. The [verification checklist](docs/14-workflow-and-checklist.md#part-4--verification-checklist) is the list to lift locally.

---

## Nov 2026 EAC update — short changelog

**New:** launcher pre-flight error codes (`error_dtrace_enabled`, `error_dotlocal`, `error_patched_boot_loader`, `error_missing_secure_core_feature`, `error_unsupported_arm64`, `error_win10_22h2_required`, `error_unrecognized_blacklisted_driver`, `error_kernel_modified`, `error_driver_verifier_enabled`, `error_case_sensitive_game_path`); tool blacklist (BattlEye, ACE-BASE, EchoAC, Cheat Engine, Xenos Injector, HideToolz, WinDbg, LiveKD, PCHunter64, PowerTool X64, CPU-Z, WinIO, RWDrv, WinPmem, WinDivert); exploit-variant names `SMEP Bypass (B)`/`(C)`; EAC private PKI `Anti-Cheat Integrity Intermediate CA1`; `game.bin` per-game hash catalog; flag family `0x1Cxx` (environmental anomalies); `REMOTE_MODULE_LOAD` pulling from `modules-cdn.eac-prod.on.epicgames.com`; `PsSetCreateProcessNotifyRoutineEx2` pre-creation veto on Win11 23H2+.

**Rotated:** hash finalizer splitmix64 → MurmurHash3; driver grew 40.2 MB → 46.2 MB; entry point `0x26F738` → `0x27C438`; monster section grew ~6.5 MB; module manifest `0x2CE200` → `0x303530` (tag count 46 → 45, `IZ` removed); `ObRegisterCallbacks` altitude up from `"321000"`; `DRIVER_LIST` IOCTL return shape expanded; all telemetry consolidated to `api.epicgames.dev` (legacy `service.easyanticheat.net` = HTTP 410); ban correlation cadence weekly → daily + near-realtime on severe chains.

**Corrected from prior public docs:** service EXE hash was mislabeled "driver"; Ed25519 → RSA (12 pubkey OIDs in `.rdata`, first at `0x2C035B6`); ChaCha20-Poly1305 → AES-GCM; TLS 1.3 → TLS 1.2; BoringSSL → mbedTLS; 34 MB blob is uncompressed VM bytecode, not Oodle; agent uses manual-map not DllMain; "CA11" label is an ASN.1 adjacency artifact (byte after `CA1` is `0x31` = SET-OF tag).

Full per-file diary: [`CHANGELOG.md`](CHANGELOG.md).

---

## Confidence tiers

- **Verified by public RE** — architectural + behavioral correct; constants rotate per build
- **Reconstructed from behavior** — observed via live tracing, pipe captures, driver probing; "what it does" is correct, instruction sequences differ per build
- **Inferred** — strong hypothesis from adjacent facts; use as IDA starting point

Sections flagged `[unverified against current corpus]` are load-bearing community observations not independently reconfirmed on the current driver TimeDateStamp.

---

## Not in scope

- Help getting unbanned. Nothing here beats server-side correlation. PoCs do not bypass live-server session signing
- Current-build cheat code. This is the detection + emulation surface, not a cheat
- Binaries. Pull them from your own Fortnite install

---

## Ack

Standing on public work:

- [Secret Club](https://secret.club/) — repeated EAC teardowns
- [can1357 / NoVmp](https://github.com/can1357/NoVmp) — VMProtect devirtualizer
- [VTIL-Core](https://github.com/vtil-project/VTIL-Core) — the IL NoVmp emits
- [hasherezade / pe-sieve](https://github.com/hasherezade/pe-sieve)
- [wbenny / HyperDbg](https://github.com/wbenny/HyperDbg)
- UnknownCheats threads — per-finding attribution in [`docs/14`](docs/14-workflow-and-checklist.md) Part 10.5
- `mrdhanz` / `@ShimadaNanaki` — UC EAC/EOS Linux-proxy (analyzed in [analysis/02](docs/analysis/02-uc-linux-proxy-emulator.md))

---

_Research notes. No license. Treat as "notes a researcher dumped to a friend."_
