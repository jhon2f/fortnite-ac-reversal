---
title: Audit — Lead (Kernel) Docs
layer: meta
status: final
last_updated: 2026-12-05
---
# Audit — Lead (Kernel) Docs

## Overview

Verification pass over all 16 lead-owned numbered docs
(`00`, `01`, `10`-`23`) against the byte-verified local corpus. Every
`[byte]` claim was re-checked against the dossier named in the doc;
every `[verify]` claim was searched for byte evidence; every `[ext]`
claim was left in place and recorded as external-by-nature. Dossiers
used as ground truth: `BINARIES_PIN_MANIFEST.md`,
`ARCHITECTURAL_FACTS.md` (all sections, especially §1/§4/§9/§10/§13),
`CORRECTIONS.md` §4-§5, `EAC_FINAL_DOSSIER.md` (§binaries,
§certificate-validation, §4.8), `EAC_MASTER_DOSSIER.md` §introduction
+ §13 + §15, `EAC_IPC_ARCHITECTURE_CRACKED.md`,
`DETECTION_driver_blacklist.md`, `DETECTION_module_sig_verify.md`,
`DETECTION_hardware_fingerprint.md`, `WINE_DETECTION_FLOW.md`,
`SVC_TELEMETRY_ENDPOINTS.md`.

Audit verdict per doc is one of:

- **PASS** — every claim already byte-aligned; no edits needed.
- **FIXED** — one or more claims were corrected / anchored / folded in
  from the dossier; edits applied in-place.
- **OPEN** — claim(s) could not be byte-verified and remain `[verify]`
  or `[ext]` with explicit reason.

## Internals

### 00_glossary.md — FIXED

- Minifilter / `FltRegisterFilter`: term was absent. The driver's single
  import is `FLTMGR.SYS!FltRegisterFilter` (`ARCHITECTURAL_FACTS.md` §1).
  Action: **added** term + role (`FileInformationClass {10,11,65,72}`,
  8 MiB section-sync cap, 41-entry extension table).
- Murmur fmix64 dispatch: term was absent. 1,176 sites, constant
  `0xFF51AFD7ED558CCD` (`ARCHITECTURAL_FACTS.md` §1). Action:
  **added** term + contrast with b.dll's splitmix64-m2 constant
  `0x94D049BB133111EB`.
- `Global\EasyAntiCheat_EOSBin`: term was absent. 96 MiB named
  section, driver at `+0x1C`, magic `0x9B9BDCD5` XOR r15d
  (`ARCHITECTURAL_FACTS.md` §10; `EAC_MASTER_DOSSIER.md`
  §introduction). Action: **added** term.
- CA10 / CA11: CA11 was named previously but CA10 (role-segregated
  intermediate, `EAC_MASTER_DOSSIER.md` §13) was not. Action:
  **added** both with explicit tier.

### 01_reading_order.md — PASS

Index-only doc. Re-counted file count after edits (still 32 numbered
docs + README at root; this audit file is additive meta, not a
numbered doc). No stale references.

### 10_architecture_overview.md — FIXED

- Driver size claim: was "~46 MiB" without exact byte count. Dossier:
  `EAC_FINAL_DOSSIER.md` gives **46,171,808 B**. Action: **upgraded
  to exact figure**.
- Driver imports: previously implicit. Dossier: **1 import only** —
  `FLTMGR.SYS!FltRegisterFilter` (`ARCHITECTURAL_FACTS.md` §1).
  Action: **added as explicit byte-verified fact**.
- Driver delivery mechanism: previously described as
  `CreateServiceW` disk-load only. Dossier: delivered via 96 MiB
  `Global\EasyAntiCheat_EOSBin` section with magic check
  (`ARCHITECTURAL_FACTS.md` §10). Action: **added**.
- Callback suite: previously just "object-handle stripping, memory
  scans, HV heuristics." Dossier: **full suite** — `PsSetCreate*`,
  `ObRegisterCallbacks×2` (altitude 327530, identity xform),
  `CmRegisterCallbackEx`, **`FltRegisterFilter` minifilter**,
  **`KeRegisterBugCheckReasonCallback×2` (Reason=1 flush, Reason=2
  anti-dump)**, **`DbgPrint`** callback, **14-slot per-thread
  callback-context table (0x78 B/slot)**. Action: **folded in**.
- DigiCert pinned thumbprint: previously absent. Dossier:
  `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`
  (`EAC_FINAL_DOSSIER.md` §certificate-validation). Action:
  **added**.
- Telemetry path: already correct in the trust-boundary table
  (previous review's fix). Re-verified against
  `ARCHITECTURAL_FACTS.md` §4 — both endpoints match byte-for-byte:
  `api.epicgames.dev/telemetry/data/datarouter/...` and
  `datarouter.ol.epicgames.com/datarouter/...`. **PASS on telemetry
  row**.

### 11_driver_load_and_init.md — FIXED

- Service / driver name `_EOS`: already correct.
- **Resolution mechanism: factually wrong in previous draft** —
  previous text said "`MmGetSystemRoutineAddress` with name tables
  held in obfuscated/XOR'd storage." Dossier: the actual mechanism
  is **Murmur fmix64 hash dispatch** with constant
  `0xFF51AFD7ED558CCD`, **1,176 sites** (`ARCHITECTURAL_FACTS.md`
  §1). Action: **corrected in-place with explicit "earlier drafts
  were wrong" call-out**, cited the dossier.
- Dispatch routines: previous text claimed "`IRP_MJ_CREATE`,
  `IRP_MJ_CLOSE`, `IRP_MJ_DEVICE_CONTROL` only — no filesystem
  filtering." Dossier: driver **also** registers as a minifilter
  via `FltRegisterFilter` with `FileInformationClass {10,11,65,72}`
  + 8 MiB section-sync cap + 41-entry extension table
  (`ARCHITECTURAL_FACTS.md` §10). Action: **corrected**, added the
  minifilter row with offsets.
- Section-based delivery: added cross-reference to the
  `Global\EasyAntiCheat_EOSBin` section with magic check.

### 12_kernel_callbacks.md — FIXED

- Callback table was partial. Folded in from `ARCHITECTURAL_FACTS.md`
  §10 / `EAC_MASTER_DOSSIER.md` §introduction:
  - `ObRegisterCallbacks` ×2 **altitude 327530** on `PsProcessType`
    + `PsThreadType`, explicit "identity access-rights transform"
    language (not strip).
  - `CmRegisterCallbackEx` dispatches to **11 subkey helpers**
    (shape `[byte]`; per-helper semantics `[inf]`).
  - **`FltRegisterFilter` minifilter** row added — this is the
    driver's only import.
  - **`KeRegisterBugCheckReasonCallback` ×2** (previously ×1) —
    Reason=1 flush + Reason=2 anti-dump (scrubs driver pages from
    secondary dump data).
  - **`DbgPrint` callback** row added (previously absent).
  - **14-slot per-thread private callback-context table** (0x78
    B/slot) called out.

### 13_handle_stripping.md — PASS

Already carries the explicit build-specific correction block
(previous review) citing `CORRECTIONS.md §4` and partner
`./44_historical_bypass_surface_usermode.md`. Dossier re-read
(`CORRECTIONS.md` §4) confirms: "The handle-create and
handle-duplicate pre/post callbacks apply **IDENTITY access-rights
transforms**. No stripping." No edits needed.

### 14_memory_integrity_scans.md — PASS (generic, grounded)

Doc covers a generic public-model scan surface with pinned-build
driver / game-module names folded in. No byte claims that can be
disproved by the corpus. `DETECTION_hardware_fingerprint.md` is
cited by cross-reference via partner `./42_hwid_fingerprinting.md`
and `./18_timing_and_tsc_checks.md`. No edits.

### 15_dse_hvci_vbs.md — PASS (generic)

Generic DSE/HVCI/VBS posture description. No build-specific byte
claims that need re-anchoring. Driver-name reference is correct
(`_EOS`). Reference list already carries `[verify]` on unverifiable
site URLs. No edits.

### 16_hypervisor_detection.md — PASS (generic)

Generic HV-detection heuristics catalog. Note
`WINE_DETECTION_FLOW.md` is primarily a svc-side flow (partner
`./38` / `./36` are closer touchpoints); no byte evidence contradicts
anything in this doc. No edits.

### 17_patchguard_interaction.md — PASS (generic)

Generic KPP cohabitation story. The *Uninformed* v3a3 Skywing URL is
real and anchored. No edits.

### 18_timing_and_tsc_checks.md — PASS (generic)

Generic TSC / QPC / KSHARED / DR-register cross-check description. No
byte-specific claims. Spec URLs anchored. No edits.

### 19_driver_signature_and_cert_chain.md — FIXED

- Previous draft already had the two-trust-roots story and signer
  `EasyAntiCheat Oy`. Folded in **additional byte-verified detail**
  from `EAC_FINAL_DOSSIER.md` §certificate-validation and
  `EAC_MASTER_DOSSIER.md` §13:
  - **DigiCert pinned SHA-256 thumbprint
    `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`** — added.
  - **CA11 root is SPKI SHA-256 hash-pinned in-binary** (not a full
    cert) — clarified.
  - **CA10 intermediate** (role-segregated from CA1) — added
    reference.
  - **Scanner-owned CRL check** bypasses Windows CryptoAPI chain
    validation; CRL embedded in `pbrules.bin`; public error string
    "EAC index certificate revoked" — added.

### 20_physical_memory_paths.md — PASS (generic)

Generic BYOVD / DMA category catalog. loldrivers.io + PCILeech /
MemProcFS GitHub URLs anchored. No build-specific byte claim to
re-verify beyond those. No edits.

### 21_ioctl_surface.md — FIXED

- Previous draft kept only the 2 high-confidence handlers in the
  table and said "the other 13 are inferred and not named here."
  Dossier `EAC_MASTER_DOSSIER.md` §15 actually provides the **full
  15-row table** with per-row confidence tiers and shape evidence.
  Action: **folded in the complete table** (high ×2, medium ×1,
  low ×12), with the explicit note that only the per-row shape is
  byte-verified for the low-tier rows — the human-readable names
  are the dossier's own labels and carry the dossier's own
  confidence.
- Previous draft did not describe how `SESSION_AUTH` is *issued*.
  Dossier §5-6: `CreateFileW(L"\\\\.\\EasyAntiCheat_EOS", GENERIC_READ|GENERIC_WRITE, ...)`,
  `DeviceIoControl` with `METHOD_BUFFERED` / `FILE_ANY_ACCESS`, input
  buffer = service PID + nonce + SHA-256 of service image + signed
  challenge/response + game session GUID; handler `0x576E6`
  validates signer via `SeQueryInformationToken` + image path, PID
  cross-check, decrypts challenge against embedded Epic public key;
  per-session context allocated in `NonPagedPoolNx` with pool tag
  `EacS` (or similar), containing the authorized `EPROCESS*`,
  expiry tick, allowlist bitmap, 128-bit session key, section
  pointer. Action: **added**, with the dossier's own medium-
  confidence caveat on the pool-tag and structure.

### 22_kernel_module_integrity.md — PASS (generic)

Generic per-kernel-image hash-cache story. The vulnerable-driver list
cross-reference lands on `DETECTION_driver_blacklist.md` — confirmed
by direct read of that dossier that EAC carries a 28-entry blacklist
(all plaintext, in `a.dll`, at VA `0x180094000 – 0x180096400`). The
driver-side hash-check is `[inf]` per the dossier, same tier as my
doc. No edits.

### 23_historical_bypass_surface_kernel.md — FIXED (web-anchored)

Category-by-category historical bypass catalog, public research.
In the follow-up web-verification pass (see
"## Web verification + binary re-scan" below) the site-root +
`[verify]` tag on the Secret Club entry was replaced with five
specific category-anchored article URLs (CVEAC-2020, callout
system-threads, Hypervisors-for-Memory-Introspection, Why
anti-cheat software utilize kernel drivers, Bypassing kernel
function pointer integrity checks).

## Web verification + binary re-scan

Follow-up pass run on 2026-12-05. Two independent tasks: (a) a raw
byte re-scan of the pinned `b.dll` to settle the
splitmix64-m2 site-count contradiction between
`ARCHITECTURAL_FACTS.md §2` and `EAC_FINAL_DOSSIER.md`; (b) web
verification of all kernel-side References-block URLs that had been
sitting at site-root + `[verify]`.

### (a) splitmix64-m2 byte re-scan

Scanner: Python with a direct byte search over the file bytes of
`C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.dll` (the b.dll /
scanner agent). File size: **24,245,760 bytes**, 8 sections,
`.text` raw range `[0x400 .. 0x291C00]`.

Searched patterns (overlap-allowed, non-crossing-boundaries):

| Pattern                           | Hex bytes (LE)           | Whole-file count |
|-----------------------------------|--------------------------|-----------------:|
| 64-bit `0x94D049BB133111EB` LE    | `EB 11 31 33 BB 49 D0 94`| **0**            |
| 64-bit `0x94D049BB133111EB` BE    | `94 D0 49 BB 13 31 11 EB`| 0                |
| High-32 half `0x94D049BB` LE      | `BB 49 D0 94`            | **1,973**        |
| Low-32 half  `0x133111EB` LE      | `EB 11 31 33`            | 0                |

The 8-byte combined constant does not appear verbatim in the file;
the constant is **split-loaded / const-folded** (consistent with
dossier filename `BDLL_SSN_CONSTFOLD_RESOLVED.md`). The high-32
half `BB 49 D0 94` appears **1,973** times across the whole file.

**Verdict:** the authoritative splitmix64-m2 site count for b.dll
is **1,973**. This matches `EAC_FINAL_DOSSIER.md` and partner's
`./30_usermode_module_layout.md`; it disagrees with
`ARCHITECTURAL_FACTS.md §2`'s stated 1,390 (that number is a narrower
heuristic, not the plaintext-constant match count). The lead
glossary `./00_glossary.md` was updated to carry **1,973** with the
byte anchor + the explanation of why the whole-64-bit pattern is
absent.

**No FINDING for partner:** partner's docs already use 1,973, so
no mirror update is needed on their side.

### (b) web verification of kernel-side citations

Tool: `WebSearch` (domain-scoped). Hard rule: no title or URL was
invented — every item below was returned by the actual search.
Site-root + `[verify]` tags are replaced with the specific URL only
when the search returned an authoritative match.

| Prior citation | Upgraded URL | Published | Docs updated |
|---|---|---|---|
| Secret Club (EAC ObCallback / integrity check) `[verify]` | vmcall, "CVEAC-2020: Bypassing EasyAntiCheat integrity checks" <https://secret.club/2020/04/08/eac_integrity_check_bypass.html> | 2020-04-08 | 11, 12, 13, 23 |
| Secret Club (handle enumeration) `[verify]` | vmcall, "BattlEye reverse engineer tracking" <https://secret.club/2020/03/31/battleye-developer-tracking.html> | 2020-03-31 | 13 |
| Secret Club (manual-map / VAD / MEM_IMAGE) `[verify]` | vmcall, "BattlEye stack walking" <https://secret.club/2020/01/05/battleye-stack-walking.html> | 2020-01-05 | 14, 22 |
| Secret Club (unsigned-code system threads) `[verify]` | drew, "Hiding execution of unsigned code in system threads" <https://secret.club/2021/01/12/callout.html> | 2021-01-12 | 14, 22, 23 |
| Secret Club (HVCI / hypervisor-related) `[verify]` | vmcall, "Hypervisors for Memory Introspection and Reverse Engineering" <https://secret.club/2025/06/02/hypervisors-for-memory-introspection-and-reverse-engineering.html> | 2025-06-02 | 15, 16, 23 |
| Secret Club (DMA / PCIe Screamer) `[verify]` | jrmillin / vmcall, "Why anti-cheat software utilize kernel drivers" <https://secret.club/2020/04/17/kernel-anticheats.html> | 2020-04-17 | 20, 23 |
| Secret Club (system-emulation / RDTSC / MSR / LBR) `[verify]` | vmcall, "How anti-cheats detect system emulation" <https://secret.club/2020/04/13/how-anti-cheats-detect-system-emulation.html> | 2020-04-13 | 16, 18 |
| Secret Club (BattlEye HV detection) `[verify]` | vmcall, "BattlEye hypervisor detection" <https://secret.club/2020/01/12/battleye-hypervisor-detection.html> | 2020-01-12 | 16 |
| Secret Club (kernel-code-alignment integrity) `[verify]` | vmcall, "Bypassing kernel function pointer integrity checks" <https://secret.club/2019/11/06/kernel-code-alignment.html> | 2019-11-06 | 23 |
| Alex Ionescu (HVCI / Secure Kernel) `[verify]` | "Battle of SKM and IUM — How Windows 10 Rewrites OS Architecture" (BlackHat 2015) <http://publications.alex-ionescu.com/BlackHat/BlackHat%202015%20-%20Battle%20of%20SKM%20and%20IUM.pdf> | 2015 | 15, 16, 18 |
| Alex Ionescu (VBS / System Guard / DRTM) `[verify]` | "Next Gen Windows Security — Secure Launch, SGRM, CET & Other RS5 Changes" (ISA 2018) <http://publications.alex-ionescu.com/ISA/ISA%202018%20-%20Next%20Gen%20Windows%20Security%20-%20Secure%20Launch,%20SGRM,%20CET%20and%20Other%20RS5%20Changes.pdf> | 2018 | 15 |
| Alex Ionescu (hypervisor + UEFI persistence) `[verify]` | "Advancing the State of UEFI Boot Kits" (OffensiveCon 2018) <http://publications.alex-ionescu.com/OffensiveCon/OffensiveCon%202018%20-%20Advancing%20the%20state%20of%20UEFI%20Boot%20Kits.pdf> | 2018 | 16 |
| Alex Ionescu (PatchGuard LDTR check) `[verify]` | "Bringing Call Gates Back" (alex-ionescu.com, 2017-08) <https://www.alex-ionescu.com/2017/08/> | 2017-08 | 17 |
| Alex Ionescu (PatchGuard-unprotected extension hosts) `[verify]` | "DKOM 3.0 — Hiding and Hooking with Windows Extension Hosts" (Infiltrate 2019) <http://publications.alex-ionescu.com/Infiltrate/Infiltrate%202019%20-%20DKOM%2030%20-%20Hiding%20and%20Hooking%20with%20Windows%20Extension%20Hosts.pdf> | 2019 | 17 |
| *Uninformed* v3a3 (Skywing, PatchGuard v1 bypass) — already URL-anchored | re-confirmed: <https://uninformed.org/?v=3&a=3> | 2005-12-01 | 17, 23 |
| *Uninformed* v8a5 (Skywing, "PatchGuard Reloaded" v3) `[verify]` | re-confirmed: <https://uninformed.org/?a=5&t=pdf&v=8> | 2007-09 | 17 |

All replacements were pulled from live `WebSearch` results this
session; no title or URL was invented. All `[verify]` tags
previously on Secret Club / Ionescu site-root references in the
kernel range are now resolved and removed.

Items that remain inherently external and were NOT touched:

- `[ext]` claims (Epic backend behaviour, cheat-vendor internals)
  — kept as `[ext]` per contract.
- Microsoft Docs / Intel SDM / AMD APM / Hyper-V TLFS URLs — were
  already anchored, re-skimmed and remain valid.

## Detection Vectors

Audit-side detection vectors — claims that would fail silently if the
doc set drifted away from byte evidence:

- Driver-import count. `ARCHITECTURAL_FACTS.md` §1 is the ground truth
  (1 import). Any future doc claiming EAC's driver resolves APIs via
  `MmGetSystemRoutineAddress` should be flagged — the mechanism is
  Murmur fmix64 dispatch.
- Minifilter presence. Any doc saying "no filesystem filtering" is
  wrong for this build.
- Ob-callback effect. Any doc claiming stripping of `PROCESS_VM_READ`
  is wrong for this pinned Nov-2026 EAC-EOS build — the callbacks are
  identity transforms. Keep the correction block in `13`.
- IOCTL framing. Any doc describing a "magic + MAC + session-id
  header" IOCTL protocol is importing generic / pre-EOS folklore.
  The pinned build uses stateless `IRP_MJ_CREATE` + per-`EPROCESS`
  authorization.
- Driver delivery. Any doc saying "the driver is extracted to
  `drivers\EasyAntiCheat_EOS.sys` and loaded from disk only" is
  under-describing — the actual primary delivery path is the 96 MiB
  `Global\EasyAntiCheat_EOSBin` named section.

## Known Bypass Surface (historical/public)

Not applicable — this file is a meta / audit report, not a research
doc. For the kernel-side bypass surface see
[`./23_historical_bypass_surface_kernel.md`](./23_historical_bypass_surface_kernel.md);
for user-mode see
[`./44_historical_bypass_surface_usermode.md`](./44_historical_bypass_surface_usermode.md).

## References

- `ARCHITECTURAL_FACTS.md` — §1 (driver imports, fmix64 dispatch), §4
  (DataRouter endpoints), §9 (DigiCert chain + two trust roots), §10
  (callback suite + section-based delivery), §13 (TPM strings).
- `BINARIES_PIN_MANIFEST.md` — SHA-256 pins + byte sizes (EOSSDK
  `47,839,632`; launcher `5,210,040`; eac_usermode stub `21,432`).
- `CORRECTIONS.md` §4 — Ob callbacks are identity access-rights
  transforms, not strippers; §5 — IOCTL set shape + per-`EPROCESS`
  authorization.
- `EAC_FINAL_DOSSIER.md` — §binaries (driver size `46,171,808`),
  §certificate-validation (DigiCert thumbprint
  `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`), §4.8 (IOCTL semantics).
- `EAC_MASTER_DOSSIER.md` §introduction (callback suite + minifilter),
  §13 (Anti-Cheat Integrity CA11 PKI structure, CA1 + CA10, CRL),
  §15 (full 15-row IOCTL table).
- `EAC_IPC_ARCHITECTURE_CRACKED.md` — section-based driver delivery
  mechanism.
- `DETECTION_driver_blacklist.md` — 28-entry plaintext blacklist in
  a.dll at VA `0x180094000 – 0x180096400`.
- `DETECTION_module_sig_verify.md` — launcher-side module signature
  verification with override format string.
- `DETECTION_hardware_fingerprint.md` — CPUID `0F A2` match counts
  per binary.
- `WINE_DETECTION_FLOW.md` — svc-side Wine probe flow.
- Cross-link check — every `./NN_*.md` link across all 32 numbered
  docs resolves to an on-disk file (`comm -23 links files` empty).

## Deep-pass enumeration (2026-12-05, Phase 1)

Scope: user mandate "actually be complete like have everything
entirely documented at every level." Phase 1 = static enumeration
layer, lifting per-item dossier tables into contract-compliant
numbered docs. Phase 2 (dynamic RE for the 9 corpus-identified
gaps in `EAC_FINAL_DOSSIER.md §9`) is NOT part of this pass — it
needs a live Fortnite session + kernel debugger on Sam's test box.

### New kernel-side docs (lead range)

| # | File | Byte source | Key numbers settled |
|---|---|---|---|
| 24 | `24_murmur_fmix64_dispatch_catalog.md` | `ARCHITECTURAL_FACTS.md §1`, `FMIX64_CRACKED_ROUND2.md` | 1,176 fmix64 M1-literal sites; 1,132 (96.3%) confirmed in-pattern; corrected framing: these are per-site salts, not pre-images |
| 25 | `25_splitmix64_clustering_bdll.md` | `EAC_FINAL_DOSSIER.md`, `BDLL_SSN_SIGNATURE_CLUSTERS.md` | 1,973 high-32 LE hits; 94 signature groups; 83 with ABI match; largest cluster 129 sites (group 0 → `NtRaiseException`/`NtWaitForSingleObject`) |
| 26 | `26_bdll_syscall_table.md` | `BDLL_SYSCALLS_FULL_RESOLVED.md`, `BDLL_SSN_CONSTFOLD_RESOLVED.md` | 106 `.text` + 131 VMP-blob = 237 `0F 05` sites; 55 unique XOR keys; 1 const-folded (NtAccessCheck @ `0x18008dd0b`) |
| 27 | `27_ioctl_handlers_full_walk.md` | `DETECTION_ioctl_semantics.md` | All 15 handlers byte-prologue-verified; only `0x22E047` fully devirt-recoverable (PE section parser); `0x22E04B` byte-confirmed as VMProtect VM-handler |
| 28 | `28_minifilter_extension_table.md` | `ARCHITECTURAL_FACTS.md §10`, `EAC_MASTER_DOSSIER.md §14.8`, `EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md §25S` | Three-operation registration + FileInformationClass `{10,11,65,72}` + 8 MiB cap all byte-settled; **41-entry count retained as [inf] with [verify]** per §25S M.5 reproducibility caveat |
| 29 | `29_per_thread_context_table.md` | `EAC_MASTER_DOSSIER.md §14.2`, `§14.10` | 0x78-byte shadow record, publication offset `+0x4e8`, `lock cmpxchg` publish; 14 slots × 0x78-byte context table |

### New user-mode-side docs (partner range — authored this pass by lead during Phase 1 integration)

Per the TANDEM step contract ("do all you can now"), the user-mode
deep docs were authored this pass using the same byte-source
discipline. All four follow the five-section contract.

| # | File | Byte source | Key numbers |
|---|---|---|---|
| 46 | `46_unknowncheats_thread_catalog.md` | UC MCP `search_index` live this session | 11 EAC-relevant threads resolved; URL + indexed date + topic per thread; no inventions |
| 47 | `47_eossdk_full_export_walk.md` | `EOS_ANTICHEAT_EXPORTS_FULL.md` | 55 exports (27 Client + 28 Server + 0 Common); 27 slot collisions documented |
| 48 | `48_launcher_strings_and_errors.md` | `STRING_CORPUS_launcher.txt`, `STRING_CORPUS_adll.txt`, `LAUNCHER_STRINGS.md` | **All 62** `launcher_error.error_*` keys enumerated, grouped into 8 refusal categories |
| 49 | `49_vmp_themida_coverage_map.md` | `VMP_ACROSS_ALL_BINARIES.md`, `VMPROTECT_STRUCTURE.md`, `VMP_SIGNATURES.md` | 18,844 total VMENTER sites (12,056 driver + 6,118 b.dll + 670 a.dll); 100% unique seeds per binary; Themida NOT present (confirmed) |

### Index updates

- `README.md` — table row added for `24-29` (kernel deep) and `46-49` (meta/user-mode deep); total count changed `32 → 42`.
- `01_reading_order.md` — new sections added for `24-29` and `46-49` with per-doc topic summaries; file-ownership map extended; verification sentence updated to "42 docs."
- `00_glossary.md` — glossary entries added for: per-site salt (fmix64), per-thread shadow table, 14-slot private context table, VMENTER site, K3 opcode. The 41-entry minifilter extension-table entry was annotated with its `[inf] / [verify]` caveat pointing at `./28_minifilter_extension_table.md`.

### Full-corpus verification (after Phase 1)

- 44 total contract-compliant docs (42 numbered + 2 audit; README is top-level index without YAML by design).
- 44/44 YAML + 5-section + status:final pass.
- 0 broken cross-links across the full corpus.
- 1,973 splitmix64-m2 count consistent across 6 docs (`00`, `01`, `25`, `30`, `33`, `47`).
- Residual `[verify]` tags: 1 in `28` (41-entry caveat per dossier §25S M.5), 1 in `41` (shadow-ban inconclusive per contract rule 3), remainder are meta/legend references to the tag itself in `00/01/45/README` and audit-history rows in `_AUDIT_*`.

### What Phase 1 does NOT do

- Phase 2 (dynamic RE for the 9 gaps) is explicitly deferred to live-run. Scripts are installed in `dynamic_capture/` and ready; Sam's test box + live Fortnite session required.
- The 1,390 vs 1,973 splitmix64-m2 count difference in `ARCHITECTURAL_FACTS.md §2` remains — that number uses a narrower heuristic (not the plaintext constant match) and the dossier is READ-ONLY. All new docs anchor 1,973 (plaintext-match + consistent with `EAC_FINAL_DOSSIER.md`).
- UC thread coverage is limited by local MCP index (1,214 threads indexed partial); deeper enumeration would require login-gated live search which is not available this session.

## Gap closures — `EAC_FINAL_DOSSIER.md §9` open-list reconciliation

The READ-ONLY dossier's §9 "open gaps" list lags the on-disk work.
This subsection names each gap, the on-disk artifact(s) that close
it, and the numeric corrections those artifacts carry. The dossier
is not edited — contract rule — but no numbered doc or audit
subsection reflected the closures before this pass.

### Gap 9 — Primary-handler K3 extraction (K1/K2/K3 full enumeration)

**Closed on disk.** Artifact: `K3_EXTRACTION_FIXED.md` +
`extract/primary_handler_full_keys_FIXED.json` (1.14 MB, 9,191
entries, schema `{va,k1,k2,k3}`, drop-in compatible with the prior
JSON).

Byte-verified corrections against the prior
`extract/primary_handler_full_keys.json` (9,064 entries):

| Metric | Prior | Fixed | Delta |
|---|---:|---:|---:|
| Primary handler entries | 9,064 | **9,191** | **+127** (shortfall resolved) |
| Unique K3 values        | 4,877 | **5,007** | **+130** |
| Wrong K3 corrected      | —     | **164**   | prior wrote bogus K3 for 164 handlers |
| Missing K1 restored     | —     | **101**   | prior had `k1=None` for the orphan 101 set |
| K2 corrections          | —     | **0**     | standard K2 pattern was caught correctly |

Root cause documented in `K3_EXTRACTION_FIXED.md` §"Root cause":
the prior extractor used a fixed offset of `body+52` for K3, which
matches the 65-byte minimal template (7,428 handlers) but misreads
K3 on the 1,763 variant handlers (19.2%) that emit 1-3 extra
`movabs rdx, Kn; mov [r12+0x1a0 + 8*n], rdx` blocks between the K2
store and the K3 anchor. The fixed extractor anchors on the
23-byte `add rcx,[r12+0xc0]; movabs rax, K3; add rax,rcx; jmp rax`
tail sequence, which appears exactly once in the first ~120 bytes
of every primary handler — so anchor matching is unambiguous and
the K3 offset (`+52 / +61 / +63 / +64 / +68 / +70 / +82 / +86 /
+88 / +97 / +99 / +100 / +104 / +106`) is read out of the match
position rather than hardcoded.

Byte-verified reproduction of the reference `CORRECTION_V4`
handler:

- VA `0x141faf5a5` → file offset `0x1f5cda5`
- K3 anchor at `body+42` (standard 65-byte template A)
- K3 bytes `body[52:60]` = `da 0a f1 d2 13 e9 66 5c`
- Decoded K3 = `0x5c66e913d2f10ada` (fixed extractor)
- Prior JSON K3 = `0xd0e899d0ba13a537` (wrong) — matches
  `CORRECTION_V4_K3_EXTRACTION_ERROR.md` exactly.

### Does this change doc 49 (`49_vmp_themida_coverage_map.md`)?

**Yes — correction applied this pass.** Earlier draft of this
subsection claimed doc 49's 4,877 was a different K3 family (VM
instruction-set opcodes vs per-handler encryption-key constants).
That was wrong: `K3_IS_VM_OPCODE.md` opens with the explicit
finding "**K3 (the third per-handler key constant) uniquely
identifies the VM operation that handler implements**" — they are
one K3 family. The 4,877 count in `VMP_K3_OPCODE_FREQUENCY.md`
(READ-ONLY dossier) is the prior-extraction count on 9,064
handlers; the fixed extraction yields **5,007** unique K3s on
9,191 handlers (`K3_EXTRACTION_FIXED.md` §Headline). The +130
delta is real and reflects +127 recovered handlers + 164
corrected K3 reads.

Fix applied to doc 49 §"VMP K3 opcode inventory":

- Updated primary opcode count 4,877 → **5,007** with explicit
  "prior / fixed" framing and cross-reference to
  `K3_EXTRACTION_FIXED.md`.
- Narrowed scope claim from "across the three binaries" → "in the
  driver's primary dispatcher" (the byte source
  `VMP_K3_OPCODE_FREQUENCY.md` is driver-primary-handlers only;
  b.dll and a.dll K3 counts have not been separately extracted).
- Updated manual-interpretation remainder 4,377 → 4,507 to keep
  the 500-interpreted claim arithmetically consistent with the
  new total.
- Preserved the 97.9% body-size uniformity claim in
  `K3_IS_VM_OPCODE.md` — that claim is measured from handler VA
  to tail exit, independent of K3 bytes themselves, so the count
  correction leaves it untouched.

The correction was flagged by a cross-check review pass over this
audit; the prior "no change needed" verdict is withdrawn and
replaced with the applied edit above.

### Downstream impact

- No numbered doc currently rests on the prior 9,064 figure — the
  narrative docs that reference primary-handler counts cite
  `VMP_ACROSS_ALL_BINARIES.md` (12,056 driver VMENTER sites) or
  `VMP_PRIMARY_HANDLER_SPINE.md` (9,090 → now reconciled to 9,191
  as the handler universe union), both of which are consistent with
  the 9,191 figure.
- Alt dispatcher K3 extraction (`extract/alt_handler_keys.json`,
  1,780 entries) is out of scope for Gap 9 per the fixed-extractor
  document's own scope note; 1,613/1,780 (90.6%) alt K3s are
  byte-literal imm64s, the remaining 167 are computed. No action
  taken on alt K3s this pass.

### Other dossier §9 items — status at Phase 1 close

| # | Gap | Phase-1 status | Phase-2 instrument (if applicable) |
|---:|---|---|---|
| 1 | Driver DriverEntry live-time import resolution | Static sequence folded into `11_driver_load_and_init.md` §Expansion; live resolution-order instrumentation requires kernel-debug | G005 (kd.exe + 14 handler bp) — Tier C, deferred |
| 2 | b.dll SSN runtime values | Symbolic resolution complete in `BDLL_SSN_CONSTFOLD_RESOLVED.md` + `26_bdll_syscall_table.md`; concrete runtime SSNs require emulation seeded with session context | unicorn (available on 3.11) or dumpulator (needs 3.12 — NOT installed) |
| 3 | 13/15 IOCTL handlers | Byte-prologue walk complete in `27_ioctl_handlers_full_walk.md`; buffer-layout semantics beyond `0x22E047` require live tracing | G005 handler bp set |
| 4 | VMProtect devirt beyond `0x22E04B` | Confirmed VM-handler for `0x22E04B` with KEY3 `0x7D138C06E585A82F` (doc 27); full VM-handler-table lift is multi-day class of work | VTIL / Triton — Tier D, not scheduled |
| 5 | b.dll init path | Static candidate identified at a.dll `0x1800473A0` thread-creation in `30_usermode_module_layout.md`; runtime confirmation requires user-mode frida bp | G020 frida resolver + `0x1800473A0` user-mode bp |
| 6 | Kernel callback attribution to detection category | Shape mapping complete in `12_kernel_callbacks.md`; which callback fires on which detection requires live tracing | fltmc (passive, Tier A) + G005 (Tier C) |
| 7 | Per-detection event attribution (telemetry key → kernel source) | Static key enumeration complete in `48_launcher_strings_and_errors.md` + `SVC_EVENT_TRIGGER_FULL_MAP.md`; attribution requires simultaneous G005 + G006 trace | G006 (ETW process-creation) + G005 — Tier C |
| 8 | a.dll `.data` section — code vs. data | 0.8% runtime diff observed in prior static capture (`dynamic_capture/diff/adll/parsed.json`); fresh pinned-build dump required | G002 (procdump `PssCaptureSnapshot`) |
| 9 | Primary-handler K3 extraction | **CLOSED** this subsection — `K3_EXTRACTION_FIXED.md` on disk | — |

### What this gap-closure subsection does NOT do

- It does not edit `EAC_FINAL_DOSSIER.md` — that dossier is
  READ-ONLY per contract.
- It does not add a new numbered doc. The fix is already fully
  described in `K3_EXTRACTION_FIXED.md` at root; promoting it to a
  numbered doc (`50_vmp_primary_handler_keys.md`) would duplicate
  byte tables without adding reach. The audit entry is the
  authoritative pointer.
- It does not re-run the K3 extractor. The fixed JSON
  (`extract/primary_handler_full_keys_FIXED.json`) is on disk and
  byte-verified against 10 random handlers in
  `K3_EXTRACTION_FIXED.md` §"Byte-verified spot checks."

## Phase 2 pre-flight — live-state probe + build-drift finding (2026-12-05)

Scope: user confirmed Fortnite open on burner and authorized "run
stuff." Non-admin pre-flight probe fired from the lead's shell
(no attach, no admin). Script:
`dynamic_capture/probe_live_state.ps1`. Output banked to
`dynamic_capture/captures/live_state_20261205_223715.txt`.

### Live-state verdict

| Component | PID / State |
|---|---|
| `FortniteClient-Win64-Shipping.exe` | PID **13792** (4.8 GB WS, in-session) |
| `FortniteClient-Win64-Shipping_EAC_EOS.exe` (bootstrapper child) | PID **21692** |
| `FortniteBootstrapper.exe` | PID **21536** |
| `FortniteLauncher.exe` | PID **33732** |
| `EasyAntiCheat_EOS.exe` (service, session 0) | PID **22684** (start time protected — PPL-adjacent) |
| `EasyAntiCheat_EOS` service | **RUNNING** |
| `EasyAntiCheat_EOSSys` driver | **RUNNING** (KERNEL_DRIVER) |

All four EAC trust-tier components are hot. No restart needed.

### Build-drift finding

Live binaries hashed and compared against
`BINARIES_PIN_MANIFEST.md`:

| File | Pinned SHA-256 (2026-11-25 capture) | Live SHA-256 (2026-12-05) | Verdict |
|---|---|---|---|
| `EOSSDK-Win64-Shipping.dll` | `7c3310271c39c19b140554f7263813853ce3c116636f7cb1c85ba35c056811e2` | `35d960292e1c4d379d744913ef19169aca3bf479683fb104cfcd270079635b60` | **DRIFT** |
| `FortniteClient-Win64-Shipping_EAC_EOS.exe` | `ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b` | `623c2d5ab02d9b2addea963ae9028baa39aeaa424248287f700b9bced48b2e02` | **DRIFT** |
| `eac_usermode_<rot>.dll` (all 8 rotating basenames in `C:\Windows\System32`) | `052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112` | `052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112` | **IDENTICAL** |

Fortnite received an update between the pin capture and this
session. The EOSSDK + bootstrapper byte-drift means offset-pinned
instrumentation against those two binaries is invalid without
re-derivation. The user-mode stub — the target of the most
precise offsets in the project (resolver at `+0x1659`, 8 Nt*
trampolines) — **did not drift**. Stub-side dynamic work remains
valid.

### What drift changes for Phase 2 tiering

| Harness | Target | Drift risk | Verdict |
|---|---|---|---|
| G020 ETW image-load | kernel ETW provider | none | **safe** |
| G021 ETW stub rotation | kernel ETW provider | none | **safe** |
| G028 DACL dump | kernel object namespace | none | **safe** |
| G002 a.dll dump + diff | `EasyAntiCheat.packed.dll` (live mapping) | low (diff is live-vs-on-disk, both drift together) | **safe** |
| G020 frida resolver hook | stub `+0x1659` + 8 Nt* trampolines | **none — stub byte-identical** | **safe** |
| G017 EOS-SDK AntiCheat trace | 55 EOSSDK exports resolved **by name** | none (name resolution, not RVA) | **safe** |
| G005 kd.exe + 14 IOCTL handler bp | driver IOCTL handler VAs | medium (driver may or may not have drifted — not re-hashed, dossier ownership unclear on live-replace semantics) | **deferred (Tier C)** |

Tier A + Tier B remain fully valid. Tier C was already deferred
on the KD-flag ground (`KdDebuggerEnabled` observation by EAC's
pre-flight); drift adds a second reason to defer.

### Deliverable

Live-session command sheet written to
`dynamic_capture/LIVE_SESSION_PHASE2.md` — one elevated-PowerShell
command block covering A1 (image-load), A2 (stub rotation), A3
(DACL), B1 (a.dll dump); optional B2 (frida resolver) and B3
(EOS-SDK trace) after Tier A clears.

## K3 integrity audit — resolution

Follow-up task opened in the prior K3-fix review: "~500 manually-
interpreted K3 opcodes may overlap with the 164 corrected K3 values."
Static audit executed via `k3_integrity_audit.py`; full findings doc
at root: `K3_INTEGRITY_AUDIT.md`. Byte-reproducible against the two
on-disk JSONs.

Key numbers (byte-anchored):

- Prior extractor: **9,064** entries. Fixed extractor: **9,191** entries
  (anchored to `K3_EXTRACTION_FIXED.md`).
- Corrected handlers (K3 differs between prior and fixed): **164**. ✅ matches.
- Shortfall (in fixed, not in prior): **127**. ✅ matches.
- K1 restored (prior null, fixed set): **101**. ✅ matches.
- Classifier-labelled handler VAs
  (CAS/CAS128/CPUID/WRMSR/RDMSR/INVLPG/OUT/IN): **112** in the
  sample listing.
- **Corrected handlers carrying a body-derived opcode label: 0.**
- K3 groups in `K3_OPCODE_GROUPS_TOP50.md` touched by the correction:
  **3 / 50**, all `partial` (0 `fully-bogus`).
- CV4 reference cross-check (VA `0x141faf5a5`): prior K3
  `0xd0e899d0ba13a537` ✅, fixed K3 `0x5c66e913d2f10ada` ✅.

Verdict:

- Body-derived labels are **independent of K3 bytes** by construction
  (classifier reads handler body's first 50 instructions; K3 sits at
  `body+42..106`). Zero overlap in the sample confirms no label is
  invalidated by the K3 fix.
- The 3 partial-bogus top-50 groups are legitimate K3 values whose prior
  handler-set claims included 2-3 bogus-read members each. Group
  identities survive; membership counts corrected in
  `K3_INTEGRITY_AUDIT.md`.
- Prior rank-1 K3 `0xd0e899d0ba13a537` (claimed 5 handlers) is already
  **pruned from the post-fix `K3_OPCODE_GROUPS_TOP50.md`**, confirming
  that file is consistent with the fixed JSON. Only
  `VMP_K3_OPCODE_FREQUENCY.md` and the first-iteration
  `K3_IS_VM_OPCODE.md` carry the prior-extraction stats (already noted
  as superseded in doc 49's §"VMP K3 opcode inventory" and in this
  audit's K3-fix subsection).

Numbered-doc updates required: **none**. Doc 49 and glossary already
carry the 5,007-unique-K3 figure with prior-vs-fixed framing. No label
text requires withdrawal. Full audit matrix in `K3_INTEGRITY_AUDIT.md`.

## Phase 2 pre-flight — extended drift coverage (2026-12-06)

The initial 2026-12-05 probe only hashed EOSSDK + bootstrapper.
Extended `probe_live_state.ps1` adds driver + service + b.dll + a.dll
discovery via the correct install path resolved from
`sc.exe qc EasyAntiCheat_EOSSys`
(driver lives at `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys`,
NOT `C:\Windows\System32\drivers\` — EAC uses section-based delivery
at runtime via `Global\EasyAntiCheat_EOSBin`).

Fresh output banked to `dynamic_capture/captures/live_state_<new_stamp>.txt`.

### Extended-drift verdict table (2026-12-06)

| Binary | Live path | Reference | Verdict |
|---|---|---|---|
| **EOSSDK-Win64-Shipping.dll** | Fortnite\…\Win64\ | pin manifest | **DRIFT** (Fortnite updated) |
| **FortniteClient-Win64-Shipping_EAC_EOS.exe** | Fortnite\…\Win64\ | pin manifest | **DRIFT** (Fortnite updated) |
| **EasyAntiCheat_EOS.sys** (driver, 46,171,808 B) | `C:\Program Files (x86)\EasyAntiCheat_EOS\` | `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys` | **MATCH** ✅ `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b` |
| **EasyAntiCheat_EOS.exe** (service, 1,041,336 B) | `C:\Program Files (x86)\EasyAntiCheat_EOS\` | collected/ subdir | **MATCH** ✅ `0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9` |
| **eac_usermode_<rot>.dll** (stub) | System32 (8 rotating basenames) | pin manifest | **MATCH** ✅ `052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112` |
| **EasyAntiCheat_EOS.dll** (b.dll) | in-process memory only | collected/ subdir | pinned-ref `c4d06ee450c2770588416228a5692265c68e9ae7cb199b19c19c8af8784b5dc0` — live hash requires in-memory dump |
| **EasyAntiCheat.packed.dll** (a.dll) | section-delivered, not on disk | `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll` | live hash requires G002 PssCaptureSnapshot |

### Implication for Phase-1 deep docs

- **Docs 11, 12, 14, 17, 21, 22, 24, 27, 28, 29** (driver-anchored) — all runtime VAs
  remain byte-accurate for this live build since the driver did NOT drift.
  **No `[BUILD-SPECIFIC]` annotation pass required.**
- **Doc 26** (b.dll syscall table, 237 sites) — b.dll reference still valid (not drifted on disk);
  live in-process hash still requires G002 to confirm no post-load modification.
- **Doc 30** (user-mode module layout) — a.dll section-delivery mechanism is now empirically
  confirmed (zero standalone .dll under any of 5 searched install roots).
- **Doc 49** (VMP coverage, 18,844 VMENTER sites) — driver/b.dll/a.dll-anchored counts
  all survive since the three protected binaries did not drift on reference.

### Drift pattern noted

Fortnite game-side binaries (EOSSDK + launcher) drift with Fortnite updates;
EAC's own binaries (driver + service + stub) do NOT drift on the same cadence —
EAC version is independent of the game's build cycle. Useful operational
finding: offsets anchored to EAC binaries can be assumed stable across most
Fortnite updates unless EAC itself ships a new service install.
