# fortnite-ac-reversal

Byte-verified reverse engineering of Fortnite's full anti-cheat stack —
EasyAntiCheat_EOS driver, the manually-mapped agent, the launcher DLL,
the service, the EOS SDK integration, the Fortnite integrity layer on
top of it, and the HWID and telemetry surfaces the ban decision reads
from. Nov 2026 build pass, pinned against the shipped sample.

**Last pin:** 2026-12-07.
Driver `EasyAntiCheat_EOS.sys` TimeDateStamp `0x6AFBE7DD` (2026-11-20 20:06:21 UTC).
Fortnite client signed 2026-11-26.
Full per-file diary: [`CHANGELOG.md`](CHANGELOG.md).

```
      driver  (.sys, 46 MB, VMP 3.x, 18,844 VMENTER sites)
         │
         │  NtDeviceIoControl / 15 IOCTLs 0x22E007 – 0x22E06B
         │
      service EXE  ──┐
         │           │  named pipe \\.\pipe\EasyAntiCheat_EOS
         │           │  3 named events, 64 KB shared memory
         │           │  AES-GCM framed, RSA session signing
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
`Anti-Cheat Integrity CA11` (private PKI, Epic-owned), a per-build
`game.bin` catalogue, and `rules.bin` AES-GCM + RSA-signed.

---

## What do you want to do?

| I want to… | Start here | Then |
|-|-|-|
| **See what every file in the repo is for** | [`FORTNITE_EAC_COMPLETE.md`](FORTNITE_EAC_COMPLETE.md) — the master dossier | [`docs/README.md`](docs/README.md) + [`research/README.md`](research/README.md) |
| **Emulate real hardware** (CPUID, SMBIOS, ACPI, EDID, TPM, PCIe DSN, disk / MAC, firmware) | [`docs/11-hwid-spoofing.md`](docs/11-hwid-spoofing.md) | [`docs/analysis/01-desire-market-emulator.md`](docs/analysis/01-desire-market-emulator.md) — real `spoof.sys` deep dive |
| **Bypass a ban / dodge a ban wave** | [`docs/10-cleaner-ban-traces.md`](docs/10-cleaner-ban-traces.md) + [`docs/11-hwid-spoofing.md`](docs/11-hwid-spoofing.md) | TPM clear + HWID rotation + BYOVD catalog in `11` Part 3, full forensic-scrub walkthrough in `corpus/root_extra/BYOVD_LOADER_FORENSIC_SCRUB_STAGES.md` |
| **Remove every on-disk trace EAC / Windows leaves** | [`docs/10-cleaner-ban-traces.md`](docs/10-cleaner-ban-traces.md) | Prefetch, Amcache, Shimcache, BAM, MUICache, SRUM, USN, VSS, WER, Timeline, Shellbags, Thumbcache, UserAssist, DPAPI, LSA, DriverStore, NTFS low-level, kernel dumps |
| **Emulate EAC on-host (service + launcher + agent stubs)** | [`docs/13-eac-emulation.md`](docs/13-eac-emulation.md) | [`pocs/eac-emu-stub/`](pocs/eac-emu-stub/) + [`pocs/eac-service-emu/`](pocs/eac-service-emu/) + [`pocs/eac-launcher-wrapper/`](pocs/eac-launcher-wrapper/) |
| **Blind the EAC kernel driver** (local ban suppression) | [`pocs/eac-kernel-blinder/`](pocs/eac-kernel-blinder/) | [`pocs/eac-blinder-integrated/`](pocs/eac-blinder-integrated/) — loader-integrated v0.3 with response faker |
| **Build a kernel / HV / SMM / UEFI / DMA / kmbox / GPU cheat** | [`docs/12-cheat-detection.md`](docs/12-cheat-detection.md) | BYOVD catalog in `11` Part 3, hypervisor + EPT patterns in `12` Part 3, DMA + MemProcFS in `12` Part 5 |
| **Reverse the driver byte-by-byte** | [`docs/02-kernel-driver.md`](docs/02-kernel-driver.md) | `corpus/devirt_chains/driver/` — 8,406 per-handler VMProtect chain dumps |
| **Reverse the user-mode agent (`b.dll`)** | [`docs/04-user-mode-agent.md`](docs/04-user-mode-agent.md) | `corpus/devirt_chains/bdll/` — 4,741 chain dumps |
| **Understand the pipe protocol / `rules.bin` / `game.bin`** | [`docs/05-pipe-protocol.md`](docs/05-pipe-protocol.md) + [`docs/06-rules-bin.md`](docs/06-rules-bin.md) | [`docs/15-protocol-recreation.md`](docs/15-protocol-recreation.md) — recreate-level dossier |
| **Defeat VMProtect 3.x in the binaries** | [`docs/08-protection-stack.md`](docs/08-protection-stack.md) | NoVmp + VTIL + unicorn fallback, `corpus/extract/` has 910 extraction scripts |
| **Fortnite-specific integrity** (UE5, server-authoritative, UEFN, FNCS, cross-play, replay) | [`docs/07-fortnite-integrity.md`](docs/07-fortnite-integrity.md) | — |
| **Read third-party reversal corpora** | [`external_research/README.md`](external_research/README.md) | hendev75 Linux-Proton kcore class + hd2mem VBS toggle + eac-eos-UC independent toolchain |
| **Mirror EAC's detection logic (defender side)** | [`docs/12-cheat-detection.md`](docs/12-cheat-detection.md) | [`docs/04-user-mode-agent.md`](docs/04-user-mode-agent.md) — every scanner + telemetry event |
| **Build a Fortnite private server / EOS backend** | [`docs/13-eac-emulation.md`](docs/13-eac-emulation.md) Part 4 | `docs/analysis/02-uc-linux-proxy-emulator.md` |
| **Read the raw plain-text teardown** | [`original/fortnite_anticheat_reversed_internals.txt`](original/fortnite_anticheat_reversed_internals.txt) | — |

---

## Repo layout

```
./
├── FORTNITE_EAC_COMPLETE.md    master dossier — every structural claim, one file, 113 KB
├── FORTNITE_EAC_RESEARCH_FINAL.txt   plain-text teardown companion
├── README.md                    this file
├── CHANGELOG.md                 per-file diary of every verified / rotated / corrected claim
├── CONTRIBUTORS.md              who owns what subtree
├── CITATION.cff                 citation metadata
├── LICENSE                      MIT
├── docs/                        numbered reading order (see docs/README.md)
├── research/                    flat research notes by surface (see research/README.md)
├── pocs/                        five compilable PoCs (+ 3 helper kits)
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

18 numbered docs sit under `docs/` as the primary reading order. The
original 00–15 core set is unchanged; the 50–55 range are the Nov 2026
additions.

| # | Doc | What's in it |
|-|-|-|
| 00 | [current-build notes](docs/00-current-build-notes.md) | What's new vs historical; BattlEye → dual-stack → EAC-only timeline |
| 01 | [on-disk inventory](docs/01-on-disk-inventory.md) | Every file EAC + Fortnite ship, every path |
| 02 | [kernel driver](docs/02-kernel-driver.md) | `EasyAntiCheat_EOS.sys` complete teardown — RVAs, 45-tag manifest, 15 IOCTLs, ETW-TI, VAD walker, ObCallbacks, signature DB |
| 03 | [user-mode launcher](docs/03-user-mode-launcher.md) | `EasyAntiCheat.exe` — spawn, inject, session token chain |
| 04 | [user-mode agent](docs/04-user-mode-agent.md) | `EasyAntiCheat_x64.dll` / `b.dll` — every scanner, telemetry endpoints, trust model, pin check, severity taxonomy |
| 05 | [pipe protocol](docs/05-pipe-protocol.md) | Frame format, opcodes, handshake, REMOTE_MODULE_LOAD |
| 06 | [rules.bin](docs/06-rules-bin.md) | File format, key derivation, every section type |
| 07 | [Fortnite integrity](docs/07-fortnite-integrity.md) | UE5 integration, server-authoritative movement / weapons / building, replay, UEFN Verse, FNCS, cross-play, mobile, cosmetics |
| 08 | [protection stack](docs/08-protection-stack.md) | VMProtect, custom VM, CFG flattening, anti-debug, anti-VM, anti-dump, IAT obfuscation |
| 09 | [EOS variant delta](docs/09-eos-variant.md) | What's different in `EasyAntiCheat_EOS.*` |
| 10 | [cleaner & ban traces](docs/10-cleaner-ban-traces.md) | Every on-disk trace Windows + EAC leaves; why cleaning doesn't beat HWID bans |
| 11 | [HWID spoofing](docs/11-hwid-spoofing.md) | Every hardware identifier + per-field spoofer mechanics + ETW-TI constraints + BYOVD catalog + spoof.sys deep dive |
| 12 | [cheat detection](docs/12-cheat-detection.md) | Kernel / HV / SMM / UEFI / DMA / kmbox / GPU cheat categories; real published exploits; BYOVD history |
| 13 | [EAC emulation](docs/13-eac-emulation.md) | Live-server bypass reality (signature-chain analysis); 3 real emulator architectures compared |
| 14 | [workflow & checklist](docs/14-workflow-and-checklist.md) | Day-by-day reversal plan, environment, tooling, verification checklist, audit of prior claims |
| 15 | [protocol recreation](docs/15-protocol-recreation.md) | Recreate-level dossier — export tables, IPC surface, `ErrRpt_*` schema, setup CLI, telemetry channels, PKI chain |
| 50 | [EAC module CDN + on-wire](docs/50_eac_module_cdn_and_onwire_format.md) | How `b.dll` is pulled from `modules-cdn.eac-prod.on.epicgames.com` — URL shape, keyless byte-transform, cache layout |
| 51 | [EAC-EOS binary internals](docs/51_eac_eos_binary_internals_fresh_reversal.md) | Fresh reversal pass pinned against the Nov 20 2026 driver |
| 52 | [Linux EAC v2 port](docs/52_linux_eac_v2_port_surface.md) | BPF LSM hook set, systemd socket activation, the pagemap + `/proc/kcore` detection gap |
| 53 | [external research index](docs/53_external_research_index_and_mcp_re_tooling.md) | Pointer to every external corpus consumed in this pass |
| 54 | [Fortnite backend client surface](docs/54_fortnite_backend_client_surface.md) | Backend endpoints the Fortnite client calls, as seen on the wire |
| 55 | [backend fork sprawl + endpoint drift](docs/55_fortnite_backend_fork_sprawl_and_endpoint_drift.md) | Why the fork tree keeps moving + the endpoint drift map |

Plus three `docs/analysis/` write-ups covering the three live emulator
approaches (`desire_market`, UC Linux-proxy, in-process MCC bypass).

---

## PoCs — five compilable builds + three helper kits

All MSVC, Windows 11, C / C++17. Rebuild each against your toolchain
before trusting any claim.

| Dir | What | Rebuild status |
|-|-|-|
| [`pocs/eac-emu-stub/`](pocs/eac-emu-stub/) | Drop-in `EasyAntiCheat_x64.dll` stub, 5-ordinal shape at byte-verified RVAs | MSVC 14.51.36231, 2026-12-06 |
| [`pocs/eac-service-emu/`](pocs/eac-service-emu/) | Service emulator — pipe server, 3 named events, 64 KB shared memory, `ErrRpt_*` seed, TPM stubs, setup CLI | MSVC 14.51.36231, 2026-12-06 |
| [`pocs/eac-launcher-wrapper/`](pocs/eac-launcher-wrapper/) | Launcher wrapper `a.dll` replacement — 5 named exports `a,b,c,d,e` at byte-verified RVAs | MSVC 14.51.36231, 2026-12-06 (`/MD` + `legacy_stdio_definitions.lib`) |
| [`pocs/eac-kernel-blinder/`](pocs/eac-kernel-blinder/) | Kernel driver that neuters the EAC driver's callback surface | MSVC 14.51.36231 + WDK 10.0.26100.0, 2026-12-06 |
| [`pocs/eac-blinder-integrated/`](pocs/eac-blinder-integrated/) | Loader-integrated blinder v0.3 with `response_faker` (local ban suppression) | MSVC 14.51.36231 + WDK 10.0.26100.0, 2026-12-06 |
| [`pocs/adll_namedobj/`](pocs/adll_namedobj/) | Decrypt kit for the launcher's named-object table | Py 3.11 |
| [`pocs/hash_dispatch/`](pocs/hash_dispatch/) | Call-site enumerator for the murmur fmix64 / splitmix64 dispatch sites | Py 3.11 |
| [`pocs/tls_pin/`](pocs/tls_pin/) | TLS pin static-xref harness + setup-wrapper caller walker | Py 3.11 |

None of these bypass server-side session signing — see
[doc 13](docs/13-eac-emulation.md) Part 2. The emulator track lets you
run Fortnite against a stand-in local EAC; the server will still
refuse the handshake because `game.bin` is signed by the private CA.

---

## Current-build anchors (byte-verified)

- Driver `EasyAntiCheat_EOS.sys` — TimeDateStamp `0x6AFBE7DD` = **2026-11-20 20:06:21 UTC**, SHA256 `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b`, 46,171,808 B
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
[doc 14](docs/14-workflow-and-checklist.md#part-4--verification-checklist)
is the list to lift locally.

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
exploit-variant names `SMEP Bypass (B)`/`(C)`; EAC private PKI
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

If you cannot reproduce a specific claim, open an issue against this
repo and the owner for that subtree (see `CONTRIBUTORS.md`) will either
fix the doc or drop the claim.

---

## Scope note

The write-ups here are documentation of a reversal, not attack
enablement. The PoCs exist to let researchers reason about the surface
concretely — "the service wants X, the agent wants Y, here's the
smallest thing that answers both" — and to let the defender side
(detection teams) see the exact handshake an impostor has to fake.
Server-side session signing is intact; nothing in this repo breaks it,
and that part is called out explicitly in doc 13.

If the thing you want is a working cheat, this is not the repo for it.
If the thing you want is a complete byte-level map of what the current
EAC-on-Fortnite stack does and what each surface looks like under the
microscope, read the master dossier and work your way out.
