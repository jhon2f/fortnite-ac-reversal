---
title: HWID Fingerprinting
layer: backend
status: final
last_updated: 2026-12-05
---

# HWID Fingerprinting

## Overview

Hardware-ID fingerprinting is what makes a ban stick to a *machine* rather
than an account. EAC collects a composite of hardware and OS identity
signals, attests them where possible (TPM), and ships them through the
telemetry channel for backend correlation. This document covers the
collection machinery (byte-verified where the corpus proves it), the
composite model (public research), and the spoofing surface. Collection
happens in user mode and kernel; the fingerprint is *consumed* by the
backend — hence the backend layer tag, with collection cross-links.

## Internals

### Byte-verified collection machinery

**CPUID probes** — every binary queries CPUID; confirmed "real" collector
sites (vendor/feature/identifier reads, not raw `0F A2` residue):
**[byte]** (`DETECTION_hardware_fingerprint.md`)

| Binary | raw `0F A2` | confirmed collectors |
|---|---:|---:|
| driver | 130 | 7 primary (+ VMP-section duplicates) |
| b.dll | 62 | 5 primary block + 15 duplicate collectors |
| a.dll | 15 | 5 primary + 3 duplicate |
| svc | 8 | 6 |
| launcher | 19 | 12 |
| eossdk | 86 | ~30 |

The driver's primary CPUID fingerprint function is at `0x140272010`
(leaf 0 vendor string + leaf 1 feature/stepping/family/model), full
disasm in `CPUID_LEAFS.md` / `DETECTION_hardware_fingerprint.md`.
**[byte]**

**TPM-backed attestation** — all TPM/attestation code lives in svc
(driver/b.dll/a.dll/launcher/eossdk carry no TBS/NCrypt strings or
imports). svc statically imports tbs.dll (5 thunks) + ncrypt.dll (4
thunks); the only TPM2 command manually assembled and submitted is
**TPM2_EvictControl (`TPM_CC = 0x120`)** — a 115-entry TPM_CC dispatch
table sits in `.rdata` at `0x4b4d60` but no code path reaches any entry
other than EvictControl. PCR reads/quotes/certify are delegated to
NCrypt + the Microsoft Platform Crypto Provider; the EK certificate is
pulled via `TpmCoreProvisioning.dll!TpmRetrieveEkCertificate`
(LoadLibraryW/GetProcAddress). AIK material and status persist under
`HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation`
(stored AttestationKey record magic `0x1eac92f3`, checked at
`0x432c69`); the persistent-quote-key handle is looked up from
Microsoft's `HKLM\...\Tpm\PlatformQuoteKeys\EacQuoteKey` value rather
than hardcoded. `AIK` (Attestation Identity Key) strings present in
a.dll and b.dll; `Ident`/`ident` telemetry schema keys in all four
binaries. **[byte]** (`DETECTION_tpm_attestation.md`,
`SVC_TPM_MANUAL_WALKTHROUGH.md`, `ARCHITECTURAL_FACTS.md` §7)

*Correction note:* older corpus summaries (`EAC_FINAL_DOSSIER.md` §4.5,
`ARCHITECTURAL_FACTS.md` §7/§10) describe in-process TPM2_CC Create
`0x153` / Load `0x157` / Certify `0x148` assembly and a hardcoded
persistent handle `0x810eac00`. The dedicated TPM audit
(`DETECTION_tpm_attestation.md`, methodology in its §8) refuted that:
those command codes appear only as entries in the `0x4b4d60` lookup
table, never written to a TPM buffer. This doc follows the dedicated
audit.

**Boot-integrity coupling** — TPM PCR 4/5/7/8 + WBCL measured-boot data
feeds `error_patched_boot_loader`; ntoskrnl `.text` hash feeds
`error_kernel_modified`. The same measurements double as machine-identity
inputs. **[byte: strings]** (`EAC_COMPLETE_DETECTION_MAP.md`)

**Registry-resident identity** — `DETECTION_registry_watchlist.md`
enumerates byte-verified registry paths with xref grading; machine-GUID
class keys (`Cryptography\MachineGuid`-family) are the canonical Windows
machine anchor **[ext]** for the specific key list beyond the graded set.

**Telemetry identity fields** — `entId`, `OSName`, `OSVer`, `BuildId`,
`SessionId` keys byte-verified in svc; EOS identity GUID tuple in svc
(`ARCHITECTURAL_FACTS.md` §5). **[byte]**

### Composite model (public research) **[ext]**

The standard EAC-class HWID composite draws from several independent
anchors so that no single change clears it:

| Anchor class | Typical sources |
|---|---|
| CPU | CPUID vendor/feature/serial-class leaves (byte-verified probes above) |
| TPM | EK/AIK-derived identity, PCR measurements (byte-verified machinery) |
| SMBIOS | UUID, board/system serials (publicly reported; in-corpus strings land in the runtime-decrypted class) |
| Storage | volume/disk serials |
| Network | MAC(s) |
| GPU | DXGI adapter description/LUID (see [./35_dxgi_and_gpu_surface.md](./35_dxgi_and_gpu_surface.md)) |
| OS | MachineGuid, install ID, build |
| Peripherals | monitor EDID, USB device serials (publicly reported) |

Server-side, the composite tolerates single-component drift (a GPU swap
doesn't reflag a machine) while flagging wholesale rotation — fuzzy-match
scoring is the publicly documented approach for AC HWID systems. **[ext]**

### Where it lands

The composite rides the telemetry channel
([./39_telemetry_channel.md](./39_telemetry_channel.md)) into backend
correlation ([./40_backend_verdict_pipeline.md](./40_backend_verdict_pipeline.md))
and is enforced as the HWID ban class in
[./41_ban_taxonomy.md](./41_ban_taxonomy.md).

## Detection Vectors

- **Spoofer inconsistency** — anchors disagreeing with each other
  (SMBIOS says one machine, TPM attestation another) is a stronger signal
  than any single value. **[ext]**, machinery **[byte]**
- **Attestation refusal** — a TPM that will not certify on a platform
  class where Epic expects one. **[inf]**
- **Composite rarity / velocity** — the same composite across many
  accounts, or one account across many composites. **[ext]**
- **Hooked collection APIs** — the byte-verified CPUID duplication across
  binaries (independent collectors rather than one shared routine) is
  consistent with cross-checking; a hooked single path can't taint every
  collector identically. **[byte]** (duplication) **[inf]** (purpose)

## Known Bypass Surface (historical/public)

Conceptual only:

- **Serial spoofing drivers/hooks** — public "HWID spoofer" tooling hooks
  or filters the collection points (SMBIOS tables, disk serial IRPs,
  WMI/Win32 providers). Counter: multi-anchor composites + kernel-side
  collection that doesn't share the hooked path. **[ext]**
- **TPM exclusion** — clearing/disabling TPM to remove the strongest
  anchor; counter: attestation-refusal scoring + boot-integrity checks
  (PCR/WBCL above). **[ext]**
- **VM migration** — playing under a VM to get a fresh synthetic
  composite; counter: hypervisor detection
  ([./16_hypervisor_detection.md](./16_hypervisor_detection.md)) — Xen/
  QEMU/VBox strings byte-verified in a.dll, QEMU in the driver. **[byte]**
- **Registry-only spoofing** — editing MachineGuid-class values; the
  shallowest class, answered by hardware anchors that don't live in the
  registry. **[ext]**

## References

- Local corpus (byte-verified): `DETECTION_hardware_fingerprint.md`,
  `CPUID_LEAFS.md`, `DETECTION_tpm_attestation.md` (authoritative TPM
  audit), `SVC_TPM_MANUAL_WALKTHROUGH.md`,
  `SVC_TPM_CALL_SITES_DISASM.md`, `DETECTION_registry_watchlist.md`,
  `EAC_COMPLETE_DETECTION_MAP.md`, `ARCHITECTURAL_FACTS.md` §5/§7
- Cross-links: [./40_backend_verdict_pipeline.md](./40_backend_verdict_pipeline.md),
  [./41_ban_taxonomy.md](./41_ban_taxonomy.md),
  [./39_telemetry_channel.md](./39_telemetry_channel.md),
  [./16_hypervisor_detection.md](./16_hypervisor_detection.md),
  [./18_timing_and_tsc_checks.md](./18_timing_and_tsc_checks.md)
- Public: TCG TPM 2.0 Library Specification
  <https://trustedcomputinggroup.org/resource/tpm-library-specification/>;
  Microsoft TBS docs
  <https://learn.microsoft.com/windows/win32/tbs/tbs-overview>
