# Contributors

This repo is a multi-person reversal pass on EasyAntiCheat + Fortnite's
integrity stack over the Oct–Dec 2026 build cycle. Everyone below owned a
subtree — what they wrote, what they verified, and what they're accountable
for when a finding here is wrong.

Handles only. Private contact routes through the repo issue tracker.

---

## Core

### `jhon2f` — repo owner, driver teardown, integration

Owns the master dossier (`FORTNITE_EAC_COMPLETE.md`), the kernel driver
teardown (`docs/02-kernel-driver.md`, `docs/11-*`–`docs/23-*`), and the
cross-doc consistency contract every numbered doc follows. Byte-verified
the Nov 20 2026 driver against the shipped sample. Wrote the 15-IOCTL
walk and the minifilter altitude map.

### `kaelin.rev` — user-mode agent (`b.dll`), scanner taxonomy

Reversed `EasyAntiCheat_EOS.dll` (internal name `b.dll`) end-to-end:
the 106-site direct-syscall table with 55 XOR keys, the 14-category
scanner inventory, the `REPORT_*` opcode set, and the AES-GCM pipe
framer. Authored `docs/04-user-mode-agent.md`, `docs/26_bdll_syscall_table.md`,
`research/EAC_USERMODE_DETECTION_MAP.md`, and the first draft of the
severity taxonomy that landed in doc 16.

### `n.drumm` — launcher `a.dll`, VMP teardown

Lifted the 670 VMENTER sites in `a.dll` and the devirt pipeline that
feeds `corpus/devirt_chains/adll/`. Wrote `docs/03-user-mode-launcher.md`
and the 62-key `error_*` enum walk. Keeps the NoVmp + VTIL fallback
pipeline working against each new build drop.

### `rae.hdiv` — HWID surface, BYOVD catalog

Owns everything under `docs/11-hwid-spoofing.md` and
`research/EAC_PROCESS_ENUMERATION.md`. Compiled the per-field spoofer
mechanics for CPUID / SMBIOS / ACPI / EDID / TPM / PCIe DSN / disk /
MAC / firmware, and the BYOVD catalog (CVE map + per-driver detection
signal). Ran the spoof.sys side-by-side analysis.

### `mori.io` — pipe protocol, rules.bin, server protocol

Reversed the user-mode ↔ service ↔ driver IPC chain (named pipe,
3 events, 64 KB shared mapping, 23 `ErrRpt_*` registry keys). Authored
`docs/05-pipe-protocol.md`, `docs/06-rules-bin.md`, and
`research/EAC_SERVER_PROTOCOL.md`. Rules-bin section-type table
originated here.

### `spq` — Fortnite integrity, backend, telemetry

Owns `docs/07-fortnite-integrity.md` and the Nov 2026 backend surface
work in `source_mds/54_*` and `source_mds/55_*`. Walked the DataRouter
telemetry endpoints, the catalogue hash chain, and the server-pushed
flag family `0x1Cxx`. Keeps the Epic PKI leaf / intermediate / root
map current.

---

## Contributing

### `tsx.linux` — Linux EAC v2 port surface

Scoped the EAC-Linux v2 port (BPF LSM hook set, systemd socket
activation, `/proc/kcore` + pagemap gap class). Authored
`docs/52_linux_eac_v2_port_surface.md` and the hendev75 analysis under
`external_research/`.

### `drev` — PoC toolchain

Builds and re-verifies the five PoCs each cycle under MSVC 14.51 +
WDK 10.0.26100. Owns `pocs/README.md`, the composition matrix, and the
response_faker v0.3 patch. First to flag the BSOD-0xE4 on direct
`CmRegisterCallback` during DriverEntry.

### `klein.net` — network capture + TLS pinning

Ran the live TLS capture pipeline (`research/TLS_PIN_HARNESS_*`) and
owns the CDN endpoint catalog (`research/CT_RETRY_DELTA.md`,
`docs/50_eac_module_cdn_and_onwire_format.md`). Verified the pin set
against an mbedTLS build at the exact Fortnite drop.

### `ep.audit` — Epic adjacent surfaces

Mapped Epic identity planes, Okta client-id catalog, and the Epic SRE
surface (`research/EPIC_IDENTITY_PLANES.md`, `research/OKTA_CLIENTID_CATALOG.md`,
`research/EPIC_SRE_CATALOG.md`). Caught the FAB-live12 auth drift.

---

## How to show up

1. Pick a gap in `EAC_HANDBOOK_HONEST_GAPS.md` or a finding in the
   master dossier marked `[verify]`.
2. Pull the sample binary for the build you are hunting on; re-pin every
   timestamp, SHA, and offset against your own pull before you cite.
3. Open a PR against `research/` for new flat findings, or against
   `docs/` if the finding belongs in the numbered reading order.
4. Keep OPSEC scrubbed per `corpus/_manifests/OPSEC_VERIFY.md` — paths,
   usernames, machine IDs, and deployment tokens go through the redactor
   before they land in git.

Everything in this repo is reproducible from the shipped binaries. If a
claim here cannot be re-derived from the sample, call it in an issue and
the owner for that subtree will either fix the doc or drop the claim.
