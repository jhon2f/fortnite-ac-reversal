---
title: Reading Order and Index
layer: meta
status: final
last_updated: 2026-12-05
---
# Reading Order and Index

## Overview

This folder ships two layers of material about EAC-for-Fortnite:

1. **The numbered documentation set** (`00` – `49`, Markdown) — written to
   a single contract, cross-linked, mixed-tier (byte-verified local
   corpus + public research). This is what you came here to read; the
   recommended paths through it are below.
2. **The underlying byte-verified corpus** — ~700+ `*.md` dossiers plus
   pinned binaries under `binaries/`, under-the-hood analyses in
   `_folder_analysis_sections/`, and archived public research in
   `more ac/` and `fortnite-ac-reversal-main/`. The numbered set cites
   these by filename; `./45_references_and_sources.md` is the index.

Everything is Markdown, UTF-8, LF. Every numbered doc shares the same
five sections: **Overview → Internals → Detection Vectors → Known Bypass
Surface (historical/public) → References**. Evidence tiers
(`[byte] / [emu] / [dyn] / [inf] / [ext] / [verify]`) are defined in
[`./00_glossary.md`](./00_glossary.md).

## Internals

### Numbered set — full listing

**Meta (`00`, `01`):**

| # | File | Topic |
|---|---|---|
| 00 | [`./00_glossary.md`](./00_glossary.md) | shared vocabulary, binary roster, evidence tiers |
| 01 | this file | reading order and index |

**Kernel & driver (`10`–`23`, lead-owned):**

| # | File | Topic |
|---|---|---|
| 10 | [`./10_architecture_overview.md`](./10_architecture_overview.md) | the four EAC components + their trust boundaries |
| 11 | [`./11_driver_load_and_init.md`](./11_driver_load_and_init.md) | service install, `DriverEntry`, self-checks |
| 12 | [`./12_kernel_callbacks.md`](./12_kernel_callbacks.md) | `PsSetCreate*NotifyRoutine*`, `ObRegisterCallbacks`, `CmRegisterCallbackEx`, etc. |
| 13 | [`./13_handle_stripping.md`](./13_handle_stripping.md) | generic model + **build-specific correction** from `CORRECTIONS.md §4` |
| 14 | [`./14_memory_integrity_scans.md`](./14_memory_integrity_scans.md) | `.text` hashing, VAD/PTE walks, DR-register checks |
| 15 | [`./15_dse_hvci_vbs.md`](./15_dse_hvci_vbs.md) | code-integrity posture inputs |
| 16 | [`./16_hypervisor_detection.md`](./16_hypervisor_detection.md) | CPUID/TSC/MSR/EPT heuristics |
| 17 | [`./17_patchguard_interaction.md`](./17_patchguard_interaction.md) | cohabitation with KPP |
| 18 | [`./18_timing_and_tsc_checks.md`](./18_timing_and_tsc_checks.md) | clocks, calibration, KSHARED cross-check |
| 19 | [`./19_driver_signature_and_cert_chain.md`](./19_driver_signature_and_cert_chain.md) | authenticode / WHQL / revocation |
| 20 | [`./20_physical_memory_paths.md`](./20_physical_memory_paths.md) | BYOVD IOCTL abuse, DMA, IOMMU posture |
| 21 | [`./21_ioctl_surface.md`](./21_ioctl_surface.md) | `\Device\EasyAntiCheat_EOS` IRP surface |
| 22 | [`./22_kernel_module_integrity.md`](./22_kernel_module_integrity.md) | per-driver hash cache |
| 23 | [`./23_historical_bypass_surface_kernel.md`](./23_historical_bypass_surface_kernel.md) | kernel-side history 2008 → present |

**Kernel deep enumeration (`24`–`29`, lead-owned, deep pass 2026-12-05):**

| # | File | Topic |
|---|---|---|
| 24 | [`./24_murmur_fmix64_dispatch_catalog.md`](./24_murmur_fmix64_dispatch_catalog.md) | all 1,176 fmix64 M1-literal sites in driver `.text`; per-site salt catalog; corrects pre-image-attack framing |
| 25 | [`./25_splitmix64_clustering_bdll.md`](./25_splitmix64_clustering_bdll.md) | all 1,973 splitmix64-m2 high-32-LE hits in b.dll; 94 syscall-ABI clusters |
| 26 | [`./26_bdll_syscall_table.md`](./26_bdll_syscall_table.md) | full table of 106 direct `syscall` instructions in b.dll `.text` + 55 XOR keys |
| 27 | [`./27_ioctl_handlers_full_walk.md`](./27_ioctl_handlers_full_walk.md) | all 15 handlers in `0x22E0xx` — per-handler VA/offset/byte-prologue/semantic |
| 28 | [`./28_minifilter_extension_table.md`](./28_minifilter_extension_table.md) | minifilter registration + `FileInformationClass {10,11,65,72}` + 8 MiB cap |
| 29 | [`./29_per_thread_context_table.md`](./29_per_thread_context_table.md) | per-thread shadow table + 14-slot private context table |

**User-mode, telemetry, network, backend (`30`–`45`, partner-owned):**

| # | File | Topic |
|---|---|---|
| 30 | [`./30_usermode_module_layout.md`](./30_usermode_module_layout.md) | launcher + a.dll + b.dll + eac_usermode stub + svc |
| 31 | [`./31_usermode_hooks.md`](./31_usermode_hooks.md) | the 8 inline `Nt*VirtualMemory` hooks + the 106 direct syscalls |
| 32 | [`./32_process_environment_scans.md`](./32_process_environment_scans.md) | module census, VAD/hash scans, blacklists |
| 33 | [`./33_input_device_integrity.md`](./33_input_device_integrity.md) | DS4Windows / Interception / ViGEm / GHUB class |
| 34 | [`./34_overlay_and_window_detection.md`](./34_overlay_and_window_detection.md) | DWM/overlay/window enumeration |
| 35 | [`./35_dxgi_and_gpu_surface.md`](./35_dxgi_and_gpu_surface.md) | DXGI/swapchain/GPU-side hooks |
| 36 | [`./36_launcher_and_easy_services.md`](./36_launcher_and_easy_services.md) | launcher verbs, cert verify, service install |
| 37 | [`./37_eos_sdk_touchpoints.md`](./37_eos_sdk_touchpoints.md) | 55 `EOS_AntiCheat*` exports + vtable slots |
| 38 | [`./38_ue5_antitamper_integration.md`](./38_ue5_antitamper_integration.md) | UE5 anti-tamper integration (with stated gap) |
| 39 | [`./39_telemetry_channel.md`](./39_telemetry_channel.md) | DataRouter endpoints, `Service/1.5.9`, Schannel pinning |
| 40 | [`./40_backend_verdict_pipeline.md`](./40_backend_verdict_pipeline.md) | Epic-side ingestion + verdict (`[ext]`) |
| 41 | [`./41_ban_taxonomy.md`](./41_ban_taxonomy.md) | ban scopes + `EOS_ACCCAR_*` + launch refusal vs ban |
| 42 | [`./42_hwid_fingerprinting.md`](./42_hwid_fingerprinting.md) | CPUID/TPM composite |
| 43 | [`./43_battleye_coexistence.md`](./43_battleye_coexistence.md) | BattlEye coexistence + conflicting-AC list |
| 44 | [`./44_historical_bypass_surface_usermode.md`](./44_historical_bypass_surface_usermode.md) | user-mode history (hands off to 20/23 for kernel/DMA) |
| 45 | [`./45_references_and_sources.md`](./45_references_and_sources.md) | master reference list + BYOVD CVE map |

**User-mode / meta deep enumeration (`46`–`49`, partner-owned, deep pass 2026-12-05):**

| # | File | Topic |
|---|---|---|
| 46 | [`./46_unknowncheats_thread_catalog.md`](./46_unknowncheats_thread_catalog.md) | UnknownCheats citation index — thread URL + date + topic + EAC relevance |
| 47 | [`./47_eossdk_full_export_walk.md`](./47_eossdk_full_export_walk.md) | all 55 `EOS_AntiCheat*` exports with RVA/VA/vtable-slot + slot collisions |
| 48 | [`./48_launcher_strings_and_errors.md`](./48_launcher_strings_and_errors.md) | all 62 `launcher_error.error_*` keys mapped to refusal condition + detection vector |
| 49 | [`./49_vmp_themida_coverage_map.md`](./49_vmp_themida_coverage_map.md) | per-binary VMProtect coverage (driver 12,056 / b.dll 6,118 / a.dll 670 VMENTER sites); Themida-negative check |

### Recommended paths

**If you want the fast tour (≈30 min read):**
`00 → 01 → 10 → 30 → 31 → 21 → 39 → 41 → 23 → 44`.

**If you want the kernel-only narrative:**
`10 → 11 → 12 → 13 → 14 → 17 → 18 → 15 → 16 → 19 → 20 → 21 → 22 → 23`.

**If you want the user-mode-only narrative:**
`30 → 31 → 32 → 33 → 34 → 35 → 36 → 37 → 38 → 39 → 40 → 41 → 42 → 43 → 44`.

**If you came here for detection coverage (which signals produce bans):**
`14 → 32 → 31 → 22 → 39 → 40 → 41 → 42`.

**If you came here for the bypass-surface story:**
`23` (kernel) + `44` (user-mode) first, then the per-topic docs they
reference.

**If you want the backing byte evidence for anything in the numbered set:**
`45` → named corpus dossier (filenames are intentionally preserved as
citations throughout).

### File-ownership map

| Range | Owner stream | Layer label in YAML |
|---|---|---|
| `00`, `01` | lead (A) | `meta` |
| `10`-`23` | lead (A) | `kernel` |
| `24`-`29` | lead (A) | `kernel` / `usermode-agent` (deep enumeration) |
| `30`-`38` | partner (B) | `user` |
| `39` | partner (B) | `network` |
| `40`-`42` | partner (B) | `backend` |
| `43`-`44` | partner (B) | `user` |
| `45` | partner (B) | `meta` |
| `46`-`49` | partner (B) | `meta` / `usermode` (deep enumeration) |

Nothing in the numbered set edits a file outside its own range. The one
cross-stream edit that was needed (the build-specific correction in
[`./13_handle_stripping.md`](./13_handle_stripping.md) citing partner's
`CORRECTIONS.md §4`-grounded finding) was applied by the lead during
integration and is called out in the Overview of that file.

### Contract fingerprint (for future passes)

Every numbered doc in this set:

- opens with a YAML block of exactly `title`, `layer`, `status`,
  `last_updated`;
- has an H1 that matches `title`;
- contains the five sections `## Overview`, `## Internals`,
  `## Detection Vectors`, `## Known Bypass Surface (historical/public)`,
  `## References` in that order;
- uses `./NN_topic.md` relative links for cross-references;
- reserves the prefix ranges `10`-`29` for kernel work and `30`-`49`
  for user-mode/telemetry/network/backend work; `00`-`09` is meta;
- contains no working bypass material; only conceptual descriptions
  with citations to public writeups or to local byte-verified dossiers.

A `grep -c '^## \(Overview\|Internals\|Detection Vectors\|Known Bypass Surface\|References\)'`
across the 42 docs returns 5 everywhere; and every `./NN_*.md` link
across the set resolves to an existing file in this directory
(verified end-to-end at the time of this writing — 2026-12-05).

## Detection Vectors

Not applicable — this file is an index. Detection vectors live in the
per-topic docs above.

## Known Bypass Surface (historical/public)

Not applicable — this file is an index. See
[`./23_historical_bypass_surface_kernel.md`](./23_historical_bypass_surface_kernel.md)
and [`./44_historical_bypass_surface_usermode.md`](./44_historical_bypass_surface_usermode.md).

## References

- [`./00_glossary.md`](./00_glossary.md)
- [`./45_references_and_sources.md`](./45_references_and_sources.md)
- Every numbered doc listed in the Internals section above.
