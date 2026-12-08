---
title: Process Environment Scans
layer: user
status: final
last_updated: 2026-12-05
---

# Process Environment Scans

## Overview

"Environment scans" are EAC's user-mode census of everything inside and
around the Fortnite process: loaded modules, memory regions (VAD), threads,
debug/exception machinery, named objects, processes on the system, and the
OS-level environment (debugger state, safe mode, path properties). This
document covers the **user-mode** half of that census; the kernel-side
notify routines and object callbacks are in
[./12_kernel_callbacks.md](./12_kernel_callbacks.md) and
[./13_handle_stripping.md](./13_handle_stripping.md).

Primary local evidence: `DETECTION_process_blacklist.md`,
`DETECTION_window_mutex_blacklist.md`, `DETECTION_module_sig_verify.md`,
`DETECTION_memory_scan_targets.md`, `DETECTION_registry_watchlist.md`,
`EAC_COMPLETE_DETECTION_MAP.md`, `CAPA_FINDINGS.md`. Tiers marked inline.

## Internals

### 1. Module census

- **PEB loader-list walk** — performed by the eac_usermode stub on attach
  (`InMemoryOrderModuleList` via `gs:[0x30]`), and independently by b.dll
  (capa flags PEB-ldr walks). **[byte/capa]** (`EAC_USERMODE_STUB_ANALYSIS.md`,
  `CAPA_FINDINGS.md`)
- **Module signature verification** — the launcher verifies CDN-downloaded
  AC modules before load, with a deliberate operator override: format string
  `"Module signature verification failed but is being overridden by '%s'."`
  at launcher `.rdata 0x41662a` (VA `0x14041722a`) with confirmed code xref.
  **[byte]** (`DETECTION_module_sig_verify.md`)
- **Certificate trust model** — two roots: the public DigiCert Authenticode
  chain (for Windows acceptance) and a private **"Anti-Cheat Integrity CA11"**
  PKI used for operational artifacts; the CA1 intermediate is embedded
  byte-identical in a.dll (`0xf4d50`) and b.dll (`0x2f46c0`); pinned SHA-256
  thumbprint `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`. **[byte]**
  (`ARCHITECTURAL_FACTS.md` §9, `AUTHENTICODE.md`)

### 2. Memory-region census (VAD)

b.dll's dominant VM-chain class is MEM_HASH_SCAN: read target memory, mix
through per-chain-unique constants, write a 64-bit fingerprint to VM context
slot `[r12+0x198]`, return for comparison against reference tables — 14,726
hash-deterministic chains, 99.86% of classified chains. **[emu]**
(`_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md`,
`_ALL_14845_HASH_EMPIRICALLY_VERIFIED.md`). Target selection for those scans
is enumerated in `DETECTION_memory_scan_targets.md`. The scan reads its own
process memory via **direct syscalls** (106 sites), so the region census is
not visible to user-mode hook monitors. **[byte]**

### 3. Process / tool census (system-wide)

| Binary | What it scans | Mechanism | Tier |
|---|---|---|---|
| launcher | `DS4Windows.exe`, `InputMapper.exe` (2 entries) | **active** `CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS)` + `Process32First/Next`, fn `0x1400d0f50` | **[byte]** |
| a.dll | 17 tool/process-name entries | passive table consumed by VMP-guarded detector cluster `0x180094000–0x180096400`, emits `launcher_error.error_*` | **[byte]** |
| a.dll | hash-matched entries (Murmur fmix1 seed `0x08266e79a7b37da5`) | names not recoverable statically | **[byte]** |
| driver/b.dll/svc/eossdk | — | no plaintext cheat-process list consumed by code (AV residue only) | **[byte]** |

(`DETECTION_process_blacklist.md`)

### 4. Window / named-object probes

Statically **falsified** for this build: no `FindWindowA/W`, no
`OpenMutexA/W`, none of the canonical debugger window-class strings
(`OLLYDBG`, `WinDbgFrameClass`, `Qt5QWindowOwnDCIcon`, `x64dbg`, …) are
present with code xrefs. The launcher's `EnumWindows` use is a "find my own
game window" callback, not a blacklist. The detection family can still exist
through a.dll's runtime-decrypted names (`OpenEventW`×3 +
`OpenFileMappingW` with names computed via `imm64 - imul(imm64, rbx)` at
runtime) and inside import-free b.dll. **[byte: negative result]**
(`DETECTION_window_mutex_blacklist.md`)

### 5. Environment gates (pre-flight)

Byte-verified string/key categories (`EAC_COMPLETE_DETECTION_MAP.md` — 62
byte-verified launcher error keys):

- Debug: `PEB.BeingDebugged`, `NtQueryInformationProcess`,
  `KUSER_SHARED_DATA` kernel-debug flags, `IsDebuggerPresent` (svc)
- Boot/OS: DSE required, safe mode, Driver Verifier, DTrace
- ntoskrnl `.text` hash → `error_kernel_modified`; boot-loader integrity via
  TPM PCR 4/5/7/8 + WBCL → `error_patched_boot_loader`
- Path properties: UNC path, disk space, NTFS case-sensitive game path,
  `.local` DLL-redirection hijack
- Wine: single `wine_get_version` probe (`0x463a77` stub); under Wine the
  detection-feature flag is silently stored 0 — feature disabled, no abort
  (`WINE_DETECTION_FLOW.md`). **[byte]**

### 6. Thread / exception machinery

b.dll capability findings (capa): direct syscalls, int3 software-breakpoint
scans, anti-debug instructions, heap-flag checks. **[byte/capa]**
(`CAPA_FINDINGS.md`) Kernel-side thread notify routines that complement
these are in [./12_kernel_callbacks.md](./12_kernel_callbacks.md); VEH/debug
register inspection is publicly documented EAC behavior **[ext]** and is
consistent with, but not byte-proven by, this corpus.

## Detection Vectors

Consolidated trigger list (user-mode observable):

1. Foreign module in the game-process loader list.
2. Unsigned/mis-signed module presented for load by the launcher pipeline.
3. Hash mismatch on any MEM_HASH_SCAN-covered region (code sections of
   sensitive modules, hook stubs).
4. Blacklisted process name (plaintext or hash class) alive in the system.
5. Debugger artifacts: PEB flags, heap flags, int3 presence, debug-port
   probe (`NtQueryInformationProcess` class `0x7` = `ProcessDebugPort`,
   loaded at `0x180091119` and `0x180091637`, reachable from the
   error-emission site `0x180092420` — `ANTIDEBUG_NtQSI_CLASSES.md`)
   **[byte]**; further NtQIP classes (30/31 debug object/flags) are
   generic-public EAC behavior **[ext]**.
6. Registry watchlist hits (`DETECTION_registry_watchlist.md` — every path
   byte-verified with xref grading; VMP images may resolve more at runtime).
7. Conflicting-AC residue (`BattlEye`, `ACE-BASE`, `EchoAC`, `HideToolz`)
   **[byte]** — see [./43_battleye_coexistence.md](./43_battleye_coexistence.md).

## Known Bypass Surface (historical/public)

Conceptual classes only:

- **Manual mapping to dodge the loader-list census** — the standard public
  answer; countered by hash scans that do not consult the loader list and by
  thread-start-address walking **[ext]**.
- **Process hollowing of a whitelisted name** — answers the process-name
  blacklist; countered by hash-matched names and module sig verification
  **[ext]**.
- **Environment patching** (PEB flags, `KUSER_SHARED_DATA`) — answers the
  debug gates; countered by re-reading the same indicators from the kernel
  side where user-mode patches do not reach
  ([./12_kernel_callbacks.md](./12_kernel_callbacks.md)) **[ext]**.
- **Runtime-only decryption windows** — because a.dll decrypts detection
  names at runtime, timing the environment so probes run against a staged
  state was discussed publicly; fragile against randomized scan scheduling
  **[ext]**.

## References

- Local corpus (byte-verified): `DETECTION_process_blacklist.md`,
  `DETECTION_window_mutex_blacklist.md`, `DETECTION_module_sig_verify.md`,
  `DETECTION_memory_scan_targets.md`, `DETECTION_registry_watchlist.md`,
  `EAC_COMPLETE_DETECTION_MAP.md`, `CAPA_FINDINGS.md`,
  `WINE_DETECTION_FLOW.md`, `AUTHENTICODE.md`
- Cross-links: [./30_usermode_module_layout.md](./30_usermode_module_layout.md),
  [./31_usermode_hooks.md](./31_usermode_hooks.md),
  [./12_kernel_callbacks.md](./12_kernel_callbacks.md),
  [./14_memory_integrity_scans.md](./14_memory_integrity_scans.md),
  [./16_hypervisor_detection.md](./16_hypervisor_detection.md)
- capa rule set: <https://github.com/mandiant/capa-rules>
