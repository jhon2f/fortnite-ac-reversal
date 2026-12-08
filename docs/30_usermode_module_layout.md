---
title: User-Mode Module Layout
layer: user
status: final
last_updated: 2026-12-05
---

# User-Mode Module Layout

## Overview

The Fortnite EAC deployment (build pinned 2026-11-17, sample set in
`EAC_FINAL_DOSSIER.md` §1) places **four distinct user-mode modules** inside
or around the game process, plus one 32-bit service process outside it. This
document maps which module lives where, how it gets loaded, and which other
modules it talks to. Evidence tiers follow the corpus convention: **[byte]**
(verified against pinned sample bytes), **[emu]**, **[dyn]**, **[inf]**,
**[ext]** (public research on other builds).

The six user-mode-relevant binaries, hash-pinned under `binaries/`
(`BINARIES_PIN_MANIFEST.md`):

| Module | Role | Arch | Size | Notes |
|---|---|---|---:|---|
| `FortniteClient-Win64-Shipping_EAC_EOS.exe` | bootstrap launcher | x64 | 5,210,040 | creates the game process **[byte]** |
| `FortniteClient-Win64-Shipping.exe` | UE5 game process | x64 | — | the protected process itself |
| `EasyAntiCheat.packed (1).dll` ("a.dll") | pre-flight loader / manual-mapper | x64 | 36,403,128 | loaded into the game process **[byte]** |
| `EasyAntiCheat_EOS.dll` ("b.dll") | in-process scanner agent | x64 | 24,245,760 | **manual-mapped**, zero imports **[byte]** |
| `eac_usermode_<13-digit>.dll` | inline-hook stub in `C:\Windows\System32` | x64 | 21,432 | rotating random basename **[byte]** |
| `EasyAntiCheat_EOS.exe` ("svc") | LocalSystem service broker | **i386** | 1,041,336 | lives outside the game, brokers driver + telemetry **[byte]** |
| `EOSSDK-Win64-Shipping.dll` | EOS SDK, hosts `EOS_AntiCheat*` exports | x64 | 47,839,632 | 55–57 AntiCheat exports **[byte]** |

The kernel side of the layout is in [./10_architecture_overview.md](./10_architecture_overview.md).

## Internals

### Load order (cold boot → runtime)

Condensed from `THE_NARRATIVE.md` and `EAC_FINAL_DOSSIER.md` §4, with tiers:

1. Launcher `FortniteClient-Win64-Shipping_EAC_EOS.exe` runs, enforces
   single-instance via the `EasyAntiCheatLauncherSemaphore` named semaphore,
   and validates its own settings JSONs (`fortnite_side/Settings.json`,
   `DefaultSettings.json`). **[byte]** (`LAUNCHER_STRINGS.md`)
2. Launcher ensures the `EasyAntiCheat_EOS` service is installed/running
   (installer verbs `install` / `uninstall` / `verify-and-install` / `repair`
   / `qa-factory-reset`). **[byte: strings]** See
   [./36_launcher_and_easy_services.md](./36_launcher_and_easy_services.md).
3. Launcher creates the game process and loads **a.dll** into it. a.dll's PE
   entry `0x1800545aa` is itself a VM dispatcher; the pre-flight pipeline
   (environment checks, blacklists) runs here. **[byte]**; a.dll loaded into a
   Python host via `LoadLibraryW` successfully **[dyn]**
   (`CORRECTIONS_V2.md`).
4. a.dll **manual-maps b.dll** into the game process. b.dll's `DllMain` is a
   stub returning TRUE (`0x18000a9ee`); it has **no IAT, no TLS directory**.
   Real initialization runs from a thread spawned by a.dll (candidate
   `CreateThread` near `0x1800473A0`). **[byte/dyn]**
5. The hook stub `eac_usermode_<random>.dll` is dropped to
   `C:\Windows\System32` and loaded into the game process; on
   `DLL_PROCESS_ATTACH` it inline-hooks 8 `Nt*VirtualMemory` APIs across every
   module already in the PEB loader list. **[byte]**
   (`EAC_USERMODE_STUB_ANALYSIS.md`; see
   [./31_usermode_hooks.md](./31_usermode_hooks.md).)
6. svc (32-bit, LocalSystem) brokers kernel↔user traffic: it receives the
   driver image through the 96 MiB named section `Global\EasyAntiCheat_EOSBin`
   (driver at offset `0x1C`, magic check
   `*(DWORD*)mapped XOR r15d == 0x9B9BDCD5`), drains driver IOCTL results, and
   POSTs telemetry. **[byte]** for the section/magic; section size **[ext]**.

### Module communication map

```
FortniteClient-Win64-Shipping_EAC_EOS.exe (launcher, x64)
        | creates
        v
FortniteClient-Win64-Shipping.exe (UE5 game, x64)
  |-- a.dll  (pre-flight; manual-maps b.dll; spawns b.dll init thread)
  |-- b.dll  (scanner; 106 direct syscalls; 0 imports)
  |-- eac_usermode_<rand>.dll (8 inline Nt* hooks)
  |-- EOSSDK-Win64-Shipping.dll (EOS_AntiCheatClient vtable @ EOS_Platform slot 0xe0)
        ^   named pipe / shared sections   ^
        |                                  |
EasyAntiCheat_EOS.exe (svc, i386, LocalSystem)
        | IRP_MJ_DEVICE_CONTROL -> \Device\EasyAntiCheat_EOS
        v
EasyAntiCheat_EOS.sys (see ./21_ioctl_surface.md)
```

IPC mechanics (named pipes, sections, events) are byte-verified in
`EAC_IPC_ARCHITECTURE_CRACKED.md`; the a.dll side consumer
`sub_18009BCAE` (`OpenEventW`×3 + `OpenFileMappingW` + `MapViewOfFile`) is the
anchor function. **[byte]**

### Why the shapes differ

| Binary | IAT | Resolution scheme | Rationale **[inf]** |
|---|---|---|---|
| b.dll | **none** | PEB-walk hash resolution (splitmix64-m2 `0x94D049BB133111EB`, 1,973 sites) + 106 direct `syscall` insns | survives manual-mapping with no loader fixups; immune to IAT hooks |
| a.dll | 31 imports | standard IAT scaffolding + VMP | minimal loader needed to bootstrap b.dll |
| eac_usermode stub | 0 static | own `GetProcAddress`-like helper `0x1800012c0` against `ntdll.dll` | no import surface to scan |
| svc | 245 | normal service IAT + 56 runtime-linking sites | runs as LocalSystem outside the game; stealth unnecessary |
| eossdk | normal | standard EOS SDK | not an EAC-authored binary |

## Expansion (deep pass 2026-12-05) — per-module byte-anchored deep docs

The row-level claims above now have per-module byte-anchored
companion docs for the two b.dll resolution schemes and the
protection posture:

- **b.dll 1,973 splitmix64-m2 sites** — full per-site shape + 94
  syscall-ABI-matched clusters →
  [`./25_splitmix64_clustering_bdll.md`](./25_splitmix64_clustering_bdll.md)
- **b.dll 106 direct syscall insns** — full RVA table + 55 unique
  XOR keys →
  [`./26_bdll_syscall_table.md`](./26_bdll_syscall_table.md)
- **Per-binary VMProtect coverage** — 18,844 total VMENTER sites
  across the three protected binaries (driver 12,056 / b.dll 6,118
  / a.dll 670), 100%-unique seeds per binary, Themida-negative
  check →
  [`./49_vmp_themida_coverage_map.md`](./49_vmp_themida_coverage_map.md)

## Detection Vectors

What this layout itself detects (details in the per-topic docs):

- **Module inventory**: the stub walks `PEB_LDR_DATA.InMemoryOrderModuleList`
  (`gs:[0x30]→Peb→Ldr→+0x18→+0x30`) on attach — any unexpected module in the
  game process is visible to hook installation and to b.dll scans. **[byte]**
- **Pre-flight blacklists**: a.dll carries a 17-entry tool/process blacklist
  consumed by a VMP-guarded detector cluster at `0x180094000–0x180096400`,
  emitting `launcher_error.error_*` with the matched name. **[byte]**
  (`DETECTION_process_blacklist.md`)
- **Conflicting anti-cheats**: plaintext entries `ACE-BASE`, `BattlEye`,
  `EchoAC`, `HideToolz` in a.dll. **[byte]** (`ARCHITECTURAL_FACTS.md` §6)
- **Environment gates**: debugger (`PEB.BeingDebugged`,
  `NtQueryInformationProcess`), kernel-debug via `KUSER_SHARED_DATA`, DSE
  required, safe mode, UNC path, NTFS case-sensitive game path, `.local`
  DLL-redirection hijack, Driver Verifier, DTrace. **[byte: strings]**
  (`EAC_COMPLETE_DETECTION_MAP.md`)

## Known Bypass Surface (historical/public)

Public research, conceptual level only — no working code here.

- **Manual-map emulation**: because b.dll is manual-mapped with no IAT,
  public cheat tooling has historically responded with manual-mapped payloads
  of their own (no loader list entry, no `LdrRegisterDllNotification`
  visibility). Counterpoint documented in this corpus: the stub hooks land
  per-module by walking the loader list, but b.dll's own scans do not depend
  on it. **[ext]**
- **Stub neutralization**: the 21 KB `eac_usermode_*.dll` has 8 ntdll fnptr
  globals in `.data` and 29 pdata-tracked functions — public writeups describe
  restoring the original 8 `Nt*` prologues or refusing the load. b.dll's 106
  **direct syscalls** exist precisely so EAC does not depend on the stub's
  view of ntdll. **[byte]** for the syscalls, **[ext]** for the bypass class.
- **Pre-flight avoidance**: a.dll's blacklist is a passive string table keyed
  to `launcher_error.error_*` emission; renaming tools defeats the plaintext
  class. The hash-matched class (Murmur fmix1 seed `0x08266e79a7b37da5`) does
  not. **[byte]**

See [./44_historical_bypass_surface_usermode.md](./44_historical_bypass_surface_usermode.md)
for the full historical surface.

## References

- Local corpus (byte-verified): `EAC_FINAL_DOSSIER.md`,
  `ARCHITECTURAL_FACTS.md`, `BINARIES_PIN_MANIFEST.md`,
  `EAC_USERMODE_STUB_ANALYSIS.md`, `EAC_IPC_ARCHITECTURE_CRACKED.md`,
  `CORRECTIONS_V2.md`, `DETECTION_process_blacklist.md`,
  `LAUNCHER_STRINGS.md`
- Cross-links: [./31_usermode_hooks.md](./31_usermode_hooks.md),
  [./36_launcher_and_easy_services.md](./36_launcher_and_easy_services.md),
  [./37_eos_sdk_touchpoints.md](./37_eos_sdk_touchpoints.md),
  [./10_architecture_overview.md](./10_architecture_overview.md),
  [./21_ioctl_surface.md](./21_ioctl_surface.md)
- EOS Anti-Cheat integration (official): <https://dev.epicgames.com/docs/game-services/anti-cheat>


---

## On-disk inventory


Everything that ships, where to find it, and how to pull it safely.

Default Fortnite install root (Epic Games Launcher default):

```
C:\Program Files\Epic Games\Fortnite\
```

Substitute your own if different. Paths below assume this root.

---

## Classic EAC bundle

Path: `FortniteGame\Binaries\Win64\EasyAntiCheat\`

| File | What it is |
|-|-|
| `EasyAntiCheat.exe` | Launcher / service-bridge. Starts the service, opens the pipe, spawns the game. |
| `EasyAntiCheat_launcher.exe` | Alternate launcher used by newer paths. |
| `EasyAntiCheat_x64.dll` | User-mode agent injected into the game. The big one — most of EAC's intelligence lives here. |
| `EasyAntiCheat.sys` | Legacy (non-EOS) kernel driver. Current live signing leaf is **"Epic Games Inc."** (THP `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`, serial `098C9339B51A60B6D52F36B70B5FAAA7`, NotBefore 2026-02-02, NotAfter 2029-02-01; chain Epic → DigiCert G4 CodeSigning CA1 → DigiCert Trusted Root G4). The legacy "EasyAntiCheat Oy" leaf only survives on `EasyAntiCheat_EOS_Setup.exe` (expired 2026-10-29, still validates via DigiCert Timestamp Responder 2026 1). Live-verified cycle 3. |
| `Settings.json` | Per-title config. On current build the EOS variant lives at `FortniteGame\Binaries\Win64\EasyAntiCheat\Settings.json` (not `%AppData%`): 352 B, 10 flat string keys, 4 of which are boolean-as-string. Live-verified cycle 3. |
| `pbrules.bin` | Encrypted rules blob — current name. (Historical: `rules.bin`.) Container decodes to 41 sub-patterns organized in 19 outer parent records / 26 section-tagged groups across `.text`, `PAGE`, `PAGEKD` tags — not the "24-rule" figure that circulated in older community notes. See [03 — sig DB](03-sig-db.md). Byte-verified cycle 1 (G004). |
| `SplashScreen.png` | Version marker. Shape changes at build boundaries. |
| `Certificates\` | Pinned certs bundle + signer intermediates. |
| `easyanticheat_<locale>.txt` | Localized error strings. Great xref anchor for error-code reversing. |

---

## EAC-EOS bundle

Path: `FortniteGame\Binaries\Win64\EasyAntiCheat_EOS\`

| File | What it is |
|-|-|
| `EasyAntiCheat_EOS.exe` | EOS launcher variant. |
| `EasyAntiCheat_EOS_x64.dll` | EOS user-mode agent. |
| `EasyAntiCheat_EOS.sys` | EOS kernel driver. 46,171,808 bytes in the current build (SHA256 `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b`, `TimeDateStamp 0x6AFBE7DD` = 2026-11-17 05:36:29 UTC). `DllCharacteristics` 0x01E0 (HIGH_ENTROPY_VA + DYNAMIC_BASE + FORCE_INTEGRITY + NX_COMPAT); `GUARD_CF` and `WDM_DRIVER` not set. `LoadConfig.GuardFlags` = 0x100 (IMAGE_GUARD_RF_INSTRUMENTED), `GuardCFFunctionCount` = 0 — CFG target table absent, CFG not enforced. Only static import is `FLTMGR.SYS!FltRegisterFilter`; everything else resolves via a VMProtect unpack stub. Historically smaller than the classic driver; current build is substantially larger. Byte-verified cycle 3. |
| `Certificates\` | Pinned certs (shared with EOS SDK's set). |
| `SplashScreen.png` | Version marker. |

See [09 — EOS variant delta](09-eos-variant.md) for what's actually different.

---

## Game binaries

Path: `FortniteGame\Binaries\Win64\`

| File | What it is |
|-|-|
| `FortniteClient-Win64-Shipping.exe` | Plain UE5 client. Still exists; doesn't go through the EAC launcher. |
| `FortniteClient-Win64-Shipping_EAC.exe` | EAC-protected launcher wrapper. This is what runs by default. |
| `FortniteClient-Win64-Shipping_EAC_EOS.exe` | EOS variant launcher wrapper. |
| `FortniteLauncher.exe` | Pre-launcher. Issues session tokens, spawns the EAC wrapper. |

The shipping EXE is ~200+ MB. The RPC boundary between EAC and the game, server-authoritative check logic, UE5 anti-cheat integration — all lives here.

---

## System-wide EAC install

The EAC installer puts a shared copy outside the Fortnite tree:

```
C:\Program Files (x86)\EasyAntiCheat\
C:\Program Files (x86)\Common Files\EasyAntiCheat\
```

The shared install exists so multiple EAC-protected games can reuse one driver. Service layout on the current EOS build (live-verified cycle 3):

- **User-mode service `EasyAntiCheat_EOS`** — WIN32_OWN_PROCESS, 32-bit host (`WOW64 = 0x14C`), `DEMAND_START`, runs as `LocalSystem`. `PROTECTION_LEVEL = NONE` (not PPL), `SERVICE_SID_TYPE = NONE`, empty `RequiredPrivileges`, empty `FailureActions`, default inherited security descriptor. One non-default ACE `(A;;RPWPRC;;;WD)` grants Everyone `SERVICE_START | SERVICE_STOP | READ_CONTROL`, which is why the Epic Launcher can start/stop it without a UAC prompt.
- **Kernel service `EasyAntiCheat_EOSSys`** — does **not** exist in the registry at rest. The EOS driver is loaded **transiently via `NtLoadDriver` at game launch** and unloaded on exit. Classic (non-EOS) builds still leave `HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat` present as `SERVICE_DEMAND_START`.
- **Cross-reboot anchors** in `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS`:
  - `ErrRpt_LastInitInfo1` = `0xFFFFF80674450000` — last driver kernel base VA, survives reboot.
  - `ErrRpt_LastInitInfo2` = `0x02C57000` — loaded image size.
  - `Attestation\QuoteKeyStatus` = `0x2` (TPM AIK provisioned), `QuoteKeyStatusCode` = `0x0` (`TPM_RC_SUCCESS`).
- **AppCompatCache** (Win11 10ts format, 567 entries) is a passive SYSTEM-readable cross-reboot evidence surface EAC can mine on next launch.

---

## Runtime-dropped — the real user-mode scanner (current build)

**Not in the bundled files above.** On the current EAC-EOS build, a user-mode stub DLL is **dropped at runtime** to `system32` with a randomized name:

```
C:\Windows\System32\eac_usermode_<13-digit-random>.dll
```

Byte-verified attributes (cycle 1 G001 / G010 / G031, cycle 3 live):

- **Size / hash:** 21,432 bytes, SHA256 `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`. Identical bytes across sessions; only the 13-digit filename component rotates.
- **Rotation cadence is service-driven, not timer-driven.** With the `EasyAntiCheat_EOS` service stopped, the drop stayed untouched for ≥127 s of live observation (cycle 3). The name rotates on service / session transitions, not on a background timer.
- **Signed** by `EasyAntiCheat Oy` via `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1` — the legacy signer; the newer first-party Epic PE chain does not cover this stub.
- **Loaded by the game process** via the usual loader path — [unverified against current corpus — the "manual-map, no LDR entry" claim carried over from prior community notes has not been reproduced on the current build; the stub is a signed DLL whose entry is reachable by ordinary resolution].
- **Trampoline surface:** eight `Nt*VirtualMemory` hooks (`NtAllocateVM`, `NtReadVM`, `NtWriteVM`, `NtProtectVM`, `NtQueryVM`, `NtFreeVM`, `NtFlushVM`, `NtSetInformationVM`) at local trampoline VAs `0x1800020e3 / 0x180002207 / 0x1800022ff / 0x1800023f7 / 0x18000250e / 0x1800025ea / 0x1800026d9 / 0x1800027f6`.
- **IPC dispatcher** at VA `0x180002902`: opens `\\.\EasyAntiCheat_EOS` via `CreateFileW` on every call (no handle caching), issues IOCTL `0x22E043` (`FILE_DEVICE_UNKNOWN`, access `R/W`, function `0x810`, `METHOD_NEITHER`) passing a 40-byte record as *both* input and output, then async-closes the handle via `QueueUserWorkItem(NtClose)`.
- **Trampoline semantic is "log-and-arbitrate":** build the 40-byte record, submit via IOCTL `0x22E043`, inspect the returned status byte. If `al != 0` the driver has written an override at `[rsp+0x38] / [rsp+0x48]` and the real `ntdll` syscall is **never** executed; if `al == 0` the shim forwards to a cached real `ntdll` function pointer. The previous community claim that IOCTL `0x22E043` was an inline/constant-reply probe is refuted — it is the `Nt*VirtualMemory` arbitrate channel.
- **State globals:** one 32-bit in-flight counter at `0x18000406c` is shared across all 24 `lock inc` / `lock dec` sites — *not* per-API as earlier notes claimed. One global bypass byte at `0x180004068`.
- The on-disk `EasyAntiCheat_EOS_x64.dll` in the Fortnite bundle still boots the EOS agent path; the dropped stub is the Nt-VM arbitrate shim rather than a "forwarder for the real scanner."

**Implication for research:** the 21,432-byte stub is small enough to copy whole before service rotation. Pair it with a dump of the EOS user-mode agent from the live game process (see [04 user-mode agent](04-user-mode-agent.md)) for a complete picture — the stub handles the kernel-arbitrated VM-syscall surface; the agent carries the scanner logic. Historical community reference: UC thread 772331 (MichButChina + yardiuu, Sept 2026); the "manual-mapped, no-LDR, forwarder-only" framing from that thread predates the cycle-3 live binary and should be treated as unverified against the current drop.

---

## Historical — BattlEye (old Fortnite builds only)

Path: `FortniteGame\Binaries\Win64\BattlEye\`

- `BEService.exe`, `BEClient_x64.dll`, `BEDaisy.sys`, `BEServer.dll`
- `Config\`, `Logs\`

Not shipping anymore. Only relevant if you're auditing a pre-2022 ban wave.

---

## Pulling files safely

Three rules.

**1. Stop the user-mode service first** so you don't race EAC's self-update. On the EOS build it's `EasyAntiCheat_EOS`; the legacy name `EasyAntiCheat` only applies to pre-EOS installs. Thanks to the non-default `(A;;RPWPRC;;;WD)` ACE on the SCM SDDL, no UAC elevation is required:

```powershell
sc stop EasyAntiCheat_EOS    # EOS build (current)
sc stop EasyAntiCheat        # legacy, if present
```

Then copy. Note that the kernel driver has no persistent service entry on the EOS build — it is loaded transiently via `NtLoadDriver` at game launch, so stopping the user-mode service is sufficient at rest.

**2. Hash everything before you touch it.**

```powershell
Get-ChildItem *.dll,*.sys,*.exe,*.bin | ForEach-Object { 
    "$($_.Name)  $((Get-FileHash $_.FullName -Algorithm SHA256).Hash)"
} | Out-File hashes.txt
```

Or with `certutil`:

```powershell
for %f in (*.dll *.sys *.exe *.bin) do @(
    certutil -hashfile "%f" SHA256 | findstr /v ":" >> hashes.txt && echo %f >> hashes.txt
)
```

**3. Keep two copies.** One you reverse. One you never touch. If EAC's service wakes up (or if you forget and launch Fortnite), the service will overwrite your working copies silently. The clean copy is your safety net.

---

## Sigcheck for version metadata

For each binary, grab the full metadata trail — signer, signing date, product version, file description:

```powershell
sigcheck -a -h EasyAntiCheat_x64.dll
```

Sign dates narrow the version window. Thumbprints identify which signing cert generation produced this build — current live leaf is `Epic Games Inc.` THP `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8` (serial `098C9339B51A60B6D52F36B70B5FAAA7`, NotBefore 2026-02-02, NotAfter 2029-02-01), chaining `DigiCert G4 CodeSigning CA1 → DigiCert Trusted Root G4`, timestamped by `DigiCert Timestamp Responder 2026 1` under CAB-F policy OID `2.23.140.1.3`. The legacy `EasyAntiCheat Oy` leaf only survives on `EasyAntiCheat_EOS_Setup.exe` and on the dropped `eac_usermode_<rand>.dll` — any other binary presenting it is either stale or spoofed. One HSM-backed EV code-signing key signs all six first-party Epic PEs. (Live-verified cycle 3.)

Build provenance per toolchain (cycle 2 META10, byte-verified):

- **`EOSSDK-Win64-Shipping.dll`** — MSVC `link.exe`. Leaks Perforce changelist `59613098@Fortnite` in `VERSIONINFO`. Latest signed 2026-11-09, SHA256 `35D96029…635B60`, 47,891,344 bytes.
- **Driver / service / launcher** — `lld-link`. ASCII `LLD PDB.` (`4C 4C 44 20 50 44 42 2E`) appears in the RSDS-GUID tail.
- **`bdll` / `adll`** — post-stripped, null RSDS GUID. `bdll` is unsigned and loaded from service ciphertext at runtime.
- **Launcher signing anomaly:** 20 d 18 h delay between `TimeDateStamp` and the signature's timestamp — flagged, cause unknown.
- **Section-name stripping:** zero VMProtect section-name hits across all seven first-party binaries. Section names are stripped everywhere, which makes `peview`-style section-based triage useless; rely on byte signatures of the VMP entry stubs instead.

---

## What to pull from the running system

Beyond on-disk files, three sources worth capturing at session start:

1. **Full registry dump** of the user-mode service `HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS` (and `…\EasyAntiCheat` on legacy installs): `ImagePath`, `Start`, `Type`, `FailureActions`, SCM SDDL. Also dump `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS` for the `ErrRpt_LastInitInfo1/2` and `Attestation\QuoteKey*` values. The EOS kernel service (`EasyAntiCheat_EOSSys`) only exists in the registry while Fortnite is running.

2. **Loaded driver list at a point in time:**

   ```powershell
   driverquery /v /fo csv > drivers.csv
   ```

   Useful to document the "what drivers were present during the session" baseline.

3. **Live network capture during launch → match → quit.** Wireshark + SSLKEYLOGFILE (works for your own browser; EAC pins its own cert so you need to patch the pin per [08 — protection stack](08-protection-stack.md) before mitmproxy can MITM EAC's traffic).

---

## Runtime-only fetches (module CDN)

EAC downloads auxiliary scanner modules at runtime via `REMOTE_MODULE_LOAD` pipe opcodes. These never appear in the installer. Capture them two ways:

- **Pipe tap.** Dump pipe frames from inside the game process; see [05 — pipe protocol](05-pipe-protocol.md).
- **CDN tap.** Fiddler/mitmproxy on `modules-cdn.eac-prod.on.epicgames.com` after patching EAC's pin check.

Both routes get you the signed module bytes; the pipe is lower effort if you're already inside the agent.

---

**Next:** [02 — Kernel driver](02-kernel-driver.md)


---

## Part 2 — Full user-mode agent walkthrough

*Comprehensive deep dive — scanner taxonomy, env scans, trust model, pin check, severity model, telemetry endpoints.*


Where most of EAC's intelligence lives. If your reversing time budget isn't weighted ≥70% here, you're budgeting wrong.

- The driver is maybe 8-10 KLOC of kernel C.
- The agent, unpacked, is probably 60-90 KLOC of user-mode C++, 30-40% of it inside VMProtect handlers you have to devirtualize before any of it reads meaningfully.

This doc covers: getting the agent readable, the **export-driven init model** (not a classic DllMain chain — that's a corrected misconception, see Part 2), every worker thread, every scanner, telemetry endpoints with exact URLs + event catalog, the trust-score model + per-handler feature flags, pin check mechanics, severity + flag-ID taxonomy. **Everything the agent does from load to unload.**

---

## Part 1 — Getting the agent into a readable state

### Where the agent actually lives

**Important:** On current-build EAC-EOS, the on-disk `EasyAntiCheat_EOS_x64.dll` is **not the true user-mode agent**. Byte-verified live (cycle 1 G001 + G010 + G031):

- EAC drops a signed user-mode stub as a randomly-named DLL into `System32`.
- Name pattern: `C:\Windows\System32\eac_usermode_<13-digit-random>.dll`. The filename rotates across sessions; the bytes are identical (SHA256 `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`, 21,432 B).
- Rotation is **session / service-driven**, not a free-running timer — cycle 3 live confirmed a 127s quiescent window with the service stopped (name did not change until the service was poked).
- Signed by **EasyAntiCheat Oy** via DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1 — this is the legacy signer, distinct from the "Epic Games Inc." leaf currently used for the EOS/driver/launcher PEs (THP `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`).
- [unverified against current corpus — carried over from prior community notes] The historical community claim that the stub is manual-mapped into the game process and that no LDR entry exists for the real agent has not been re-verified against the live installed build by the current corpus cycles. What IS byte-verified: the stub itself is a thin IOCTL-forwarding layer (see "trampoline semantic" below), with the heavy scanner logic sitting in the companion `b.dll` module (see Part 7.5).

### What the usermode stub actually does (byte-verified, cycle 1 G010)

The `eac_usermode_<random>.dll` stub installs **8 Nt*VirtualMemory inline trampolines** and routes every call through an IPC dispatcher that talks to the driver via IOCTL:

| Hooked API | Local trampoline VA |
|-|-|
| `NtAllocateVirtualMemory` | `0x1800020e3` |
| `NtReadVirtualMemory` | `0x180002207` |
| `NtWriteVirtualMemory` | `0x1800022ff` |
| `NtProtectVirtualMemory` | `0x1800023f7` |
| `NtQueryVirtualMemory` | `0x18000250e` |
| `NtFreeVirtualMemory` | `0x1800025ea` |
| `NtFlushVirtualMemory` | `0x1800026d9` |
| `NtSetInformationVirtualMemory` | `0x1800027f6` |

**IPC dispatcher at VA `0x180002902`:** opens `\\.\EasyAntiCheat_EOS` via `CreateFileW` on each call (no handle caching), issues `IOCTL 0x22E043` (`FILE_DEVICE_UNKNOWN`, `Access=R/W`, `Function=0x810`, `METHOD_NEITHER`) passing a 40-byte record as **both** input and output, then async-closes the handle via `QueueUserWorkItem(NtClose)`.

**Trampoline semantic — log-and-arbitrate:** build the 40-byte record, submit via IOCTL, then branch on `al`. If `al != 0` the driver supplied an override at `[rsp+0x38]` / `[rsp+0x48]` and the real ntdll syscall **never executes**. If `al == 0`, forward to the cached real-ntdll function pointer.

In-flight counter is a **single global dword** at `0x18000406c` — all 24 `lock inc` / `lock dec` sites resolve there (NOT per-API; corrects earlier docs that framed it as per-API). Bypass flag is a single global byte at `0x180004068`.

**IOCTL correction:** earlier revisions of this doc (and `DETECTION_ioctl_semantics.md §4.7`) framed `IOCTL 0x22E043` as an inline / constant-reply channel. That is **byte-refuted**. `0x22E043` is the Nt*VirtualMemory arbitrate channel, period.

### Reversing workflow

The on-disk DLL is VMProtect-packed. Workflow:

1. **Dump from memory** after full init inside the game. Target the live scanner module (`b.dll`, see Part 7.5), not the on-disk forwarder.
2. **Scylla** the dump to rebuild the IAT from resolved pointers.
3. **NoVmp** the VMP regions. Section names are stripped on every current binary (zero VMProtect section-name hits across all 7 PEs in cycle 2 META10), so rely on handler-shape fingerprinting rather than section names.
4. **Hand-lift residual handlers** with unicorn-engine + VTIL.
5. **Label subsystems.**

Plan on a week minimum if you haven't done VMProtect devirt before. NoVmp covers the majority of handlers across most EAC builds; the rest you fingerprint one at a time.

Full protection-stack details in [08 — protection stack](08-protection-stack.md).

---

## Part 2 — The REAL entry model (not a classic DllMain chain)

### CORRECTION (Dec 2026 audit)

Earlier revisions of this doc showed a classic `DllMain → init chain → spawn workers` pattern for the user-mode agent. **That's wrong architecturally.** EAC's user-mode scanner does NOT initialize from `DllMain`.

What IS byte-verified: the scanner module (`b.dll` — see Part 7.5) is unsigned and loaded from the service's ciphertext blob at runtime (cycle 2 META10). The user-mode service process (`EasyAntiCheat_EOS.exe`) is what stages it; Windows' loader never calls `DllMain` on `b.dll` because it never sees `b.dll`. [unverified against current corpus — carried over from prior community notes] The specific manual-map-into-game-process story was sourced from UC community threads and has not been re-verified end-to-end against the live installed build by the current corpus cycles; the downstream export-driven init model below is consistent with the observed EOS SDK ↔ EAC interface, but should be checked against your own dump.

### The actual layered structure

Two distinct user-mode components:

```
C:\Program Files\Epic Games\Fortnite\...\EasyAntiCheat\
    EasyAntiCheat_EOS_x64.dll         <- bundled on disk
                                         Thin FORWARDER STUB
                                         DllMain is minimal
                                         Does NOT contain the scanner logic
                                         Called by EOS SDK / game IAT

C:\Windows\System32\
    eac_usermode_<Random>.dll         <- dropped at runtime by EAC service
                                         Random name per install / session
                                         MANUAL-MAPPED into the game process
                                         No LDR entry
                                         DllMain is NOT auto-invoked by Windows
                                         This is the real scanner
```

### Why there's no classic DllMain-based init chain

**Windows does not automatically call `DllMain` on manual-mapped modules.** `LoadLibrary` calls `DllMain`. Manual mapping (`VirtualAllocEx` + `WriteProcessMemory` + relocate + fix IAT) skips it unless the mapper explicitly jumps to it.

And EAC specifically avoids having the mapper jump to `DllMain` of the scanner, because:

1. **A new thread calling DllMain is visible.** EAC's own `PsSetCreateThreadNotifyRoutine` catches thread creation into a protected process — if EAC used `CreateRemoteThread` to call its own scanner's DllMain, it would flag against its own rules.
2. **EAC specifically detects classic DllMain-triggered injection patterns in CHEAT loaders** (see "Cheat-side mirror" below). Using the same pattern for its own agent would be inconsistent.
3. **Export-driven initialization is cleaner** — the EOS SDK calls specific EAC exports at known lifecycle points (session begin, poll status, end session). Init tied to those lifecycle calls matches what the game actually needs.

### Where initialization actually happens

Init is **deferred and export-driven**. The EOS SDK (`EOSSDK-Win64-Shipping.dll`) calls into EAC's exports on lifecycle events:

| EOS SDK call | What EAC does |
|-|-|
| `EOS_Initialize` | Pre-session: no pipe, no driver call. Just set up internal state tables inside the agent. |
| `EOS_Platform_Create` | Still pre-session. Reserve platform handle. |
| `EOS_Platform_GetAntiCheatClientInterface` | Returns the AntiCheat client handle. Still pre-session. |
| **`EOS_AntiCheatClient_BeginSession`** | **This is where real work happens**: parse session token, connect pipe to launcher, driver session auth via IOCTL, spawn worker threads, environment sweep, install game hooks. |
| `EOS_AntiCheatClient_PollStatus` | Periodic game-driven poll — reports pending state transitions. |
| `EOS_AntiCheatClient_ReceiveMessageFromServer` | Server → client AC packet; agent dispatches to scanner logic. |
| `EOS_AntiCheatClient_AddNotifyMessageToServer` | Game registers a callback for outbound AC messages. |
| `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` | Game registers a callback for integrity-violation notifications. |
| `EOS_AntiCheatClient_EndSession` | Tears down pipe, stops workers, drops driver auth. |

**Pseudocode of the actual `BeginSession` handler** (what the earlier incorrect DllMain section was trying to describe):

```c
EOS_EResult
EAC_AntiCheatClient_BeginSession(EOS_HAntiCheatClient h,
                                 const EOS_AntiCheatClient_BeginSessionOptions* opts)
{
    if (!parse_session_token_from_opts(opts))
        return EOS_InvalidParameters;

    verify_own_integrity_first_tick();        // self-check
    pipe_connect();                            // to EasyAntiCheat_EOS.exe
    pipe_hello();
    driver_session_auth();                     // IOCTL_EAC_SESSION_AUTH
    // Note: for the Nt*VM arbitrate channel (IOCTL 0x22E043) the code is
    //       sent verbatim (byte-verified, cycle 1 G010). The pre-Dec-2026
    //       community claim that ALL EAC IOCTLs are XOR'd against a session
    //       cookie has not been re-verified on current builds — see Part 5.
    // Note: rules.bin is typically loaded/decrypted by the SERVICE, not here.
    //       The service pushes parsed rules to the scanner via the pipe.
    environment_sweep_once();                  // anti-vm, anti-debug,
                                               // initial module probe,
                                               // SMBIOS fingerprint cache
    spawn_worker_threads();                    // scan/pipe/telemetry/integrity/input/capture/env
    install_game_hooks();                      // EOS SDK ordinal-call integration

    return EOS_Success;
}
```

### What the bundled on-disk DLL's DllMain actually does

Minimal. Typical pattern for an EOS-API-compatible stub:

```c
BOOL WINAPI DllMain(HINSTANCE h, DWORD why, LPVOID rsv)
{
    if (why == DLL_PROCESS_ATTACH) {
        DisableThreadLibraryCalls(h);          // reduce DLL_THREAD_* noise
        // That's essentially it. Maybe some TLS slot init.
        // No pipe, no driver auth, no workers.
    }
    return TRUE;
}
```

This matches the pattern observed in the publicly-analyzed UC emulator source ([analysis/02](analysis/02-uc-linux-proxy-emulator.md)) which is explicitly designed as a drop-in replacement for the bundled `EasyAntiCheat_EOS_x64.dll` — its own `DllMain` is minimal, and it implements the EOS exports that do the real work.

### Why thread-creation into a protected process is a general risk surface

The driver subscribes to `PsSetCreateThreadNotifyRoutine`; any new thread whose start address falls outside a whitelisted module is a trivially-flaggable event. Any approach that creates a fresh thread with its entry point inside an unmapped / unverified region trips this surface. That is a byte-anchored property of the driver, not a community rumor.

The downstream consequence — classic `CreateRemoteThread(LoadLibraryA, …)` and `QueueUserAPC(LoadLibraryA, …)` injectors are detected on sight — follows straightforwardly. Specific BYOVD offsets, trampoline DLL names, and injection recipes are build-specific and rotate; derive them against a fresh dump before using any specific value.

### Implication for reversers

If you're trying to reverse the real EAC scanner:
1. **Don't look at `EasyAntiCheat_EOS_x64.dll`'s DllMain** for the scanner logic — it's not there.
2. **Dump the manual-mapped region** inside a live Fortnite game process.
3. **Trace the EOS exports** the game calls — that's where the real init happens.
4. **`EOS_AntiCheatClient_BeginSession`** is the critical function to analyze — it's the gateway to the scanner's real work.

---

## Part 3 — Worker threads (spawned at BeginSession, NOT at DllMain)

Workers spawn inside `EOS_AntiCheatClient_BeginSession` (see Part 2). They are not present before the game explicitly asks for an AC session.

| Thread | Cadence | Job |
|-|-|-|
| `scan_worker` | ~2s | Rotates module / window / thread / hook scans. |
| `pipe_worker` | blocking | Read incoming launcher messages, dispatch. |
| `telemetry_worker` | batched | Compress + encrypt + TLS to backend. |
| `integrity_worker` | ~2s (jittered) | Self + game module + system-DLL hashes. |
| `input_worker` | continuous | Mouse/keyboard hooks, distributional stats. |
| `capture_worker` | server-gated | DXGI OutputDuplication + Win32 `Graphics.Capture`. |
| `env_worker` | ~30s | Environmental drift check (SMBIOS, MAC, disk serial, machine GUID). |

**Workers are torn down on `EOS_AntiCheatClient_EndSession`** — not left running across session boundaries. Each new session gets a fresh worker set.

---

## Part 4 — Pipe client

Wraps named-pipe I/O. After `HELLO` the payloads are **AES-GCM** under a session ephemeral key the launcher sends in `WELCOME`.

**CORRECTION (2026-12-05 audit)**: earlier revisions of this doc claimed the pipe used ChaCha20-Poly1305. Byte-scan of the current binaries (driver TDS `0x6AFBE7DD` = 2026-11-20, Fortnite client signed 2026-11-26) finds **zero** occurrences of "ChaCha", "Poly1305", or "XChaCha". The agent DLL contains AES mode strings: `AES-128-CBC`, `AES-128-GCM`, `AES-256-CBC`, `AES-256-GCM`. Pipe AEAD is AES-GCM (128 or 256 bit), not ChaCha20-Poly1305. Note also (cycle 2 G014) that two previously-suspected "AES Rcon" sites in `a.dll` (`0x1800f3ee0`, `0x1800f3f38`) are **byte-refuted** — they are power-of-2 / saturating bitmask tables, not Rcon; the real AES primitive sits behind the VMP region at `0x18221a000` and is not statically attributable.

See [05 pipe protocol](05-pipe-protocol.md) for frame format and opcode list.

---

## Part 5 — Driver client

For the Nt*VirtualMemory arbitrate channel the usermode stub uses the IOCTL code **directly, with no XOR transform** (byte-verified cycle 1 G010): `DeviceIoControl(handle, 0x22E043, in40, 40, out40, 40, &bytes, NULL)` where the handle is a fresh open of `\\.\EasyAntiCheat_EOS` per call. 15 distinct IOCTL codes are exposed, `0x22E007 .. 0x22E06B`, all `METHOD_NEITHER` (cycle 1 G019).

[unverified against current corpus — carried over from prior community notes] Earlier revisions showed a `code ^ g_sessionCookie` XOR wrapper for *other* IOCTLs beyond the arbitrate channel. The corpus has not refingerprinted that XOR wrapper on the current build; the 13 non-`0x22E043` handler shapes still require live-WinDbg bringup (cycle 1 G005 dynamic kit) to characterize. If your own build shows a session-cookie XOR on top of `DeviceIoControl`, confirm the derivation path against the session-auth handshake before trusting it.

---

## Part 6 — Rules engine

Loads `pbrules.bin` at init, decrypts, parses sections. See [06 rules.bin](06-rules-bin.md) for the file format.

Runtime matching lives behind functions roughly shaped like:

```c
BOOL eac_rules_match_module(const wchar_t* path, const uchar hash[32]);
BOOL eac_rules_match_process(const wchar_t* exe);
BOOL eac_rules_match_window(const wchar_t* className);
BOOL eac_rules_match_driver(const UCHAR hash[32]);
BOOL eac_rules_match_signer(const UCHAR certThumb[32]);  // current
BOOL eac_rules_match_smbios(int kind, const char* value); // current
```

Each dispatches into the appropriate rule section, iterates entries, checks match-mode (hash / path-suffix / pattern / signer / SMBIOS-field), returns the severity tag.

---

## Part 7 — Scanners

The part most writeups are hazy on because there are a lot of them.

### 7.1 — Module scanner

Runs on timer, also fires on every image-load notification piped from the driver.

- Calls `GET_MODULES` for the game process. Walks LDR. Matches each entry against rules.bin module sections. Hash match → high severity. Path-suffix or pattern → medium.
- Calls `GET_VAD`. Builds a set of every executable VAD region. For each, checks whether an LDR entry covers that range. If not and the region is executable, flag.
  - `VadImageMap` without LDR → "unlinked image."
  - `VadPrivate` with executable protection → "shellcode region."
- **Transient-executable detector (current-build):** two VAD snapshots two seconds apart. Any region that was R/W in the first and R/X in the second (flipped while we weren't looking) is flagged.
- **Entropy check:** walk executable VADs, compute Shannon entropy on a 64KB sample. Real x86 code sits around 6.0-6.5 bits/byte. Packed or encrypted code runs 7.5+. Over threshold → flag.

### 7.2 — Window scanner

The overlay / ESP detector.

- `EnumWindows` callback grabs classname and title for every top-level window.
- Matches against rules.bin window sections. Known cheat UI classes flagged on sight.
- **Transparent-topmost windows over the game's client rect get flagged** even if the class isn't known — the pattern itself is suspicious.
- Legit overlays (Discord, NVIDIA, Steam) have their properties on an internal baked-in whitelist.
- **Current-build addition:** windows with no owner but rendering via d3d11/d3d12 directly get flagged.

### 7.3 — Thread scanner

- `NtQuerySystemInformation(SystemProcessInformation)`, filter to own pid, iterate threads.
- Classify start addresses the same way the driver's thread callback does.
- User-mode cross-check in case the driver's callback path got subverted.

### 7.4 — Hook detector

Periodically loads a clean copy of important system DLLs and diffs `.text` pages against in-memory.

Modules checked (current build):

```
ntdll.dll, kernel32.dll, kernelbase.dll, user32.dll, win32u.dll,
d3d11.dll, d3d12.dll, dxgi.dll, gdi32.dll, gdi32full.dll
```

Historical approach was to load the "clean copy" from `\KnownDlls`. Current builds bundle their own known-good baselines (section hashes + raw bytes for the first ~16 KB of `.text` of each module). The change is in response to cheats modifying the `\KnownDlls` section objects before the agent could consult them.

**Export-pointer check (current).** Several key exports (`NtOpenProcess`, `NtReadVirtualMemory`, `LdrLoadDll`, `NtCreateFile`, …) are resolved at agent init and cached. Periodically re-resolved; mismatch flags "export rebound."

### 7.5 — DXGI frame capture

Gated by server-side config.

- Reference `d3d11` device, `OutputDuplication` object on monitor 0.
- Every N seconds, composited frame captured.
- **Current-build also uses `Graphics.Capture` API on win11** — desktop duplication misses some overlay compositions.
- Frames are JPEG-compressed (or AVIF on current, smaller payload). Shipped via telemetry.
- Backend runs vision models looking for aim circles, bounding boxes, crosshair overlays that the window scanner would never see.

### 7.6 — Input anomaly detector

- Hooks `WH_MOUSE_LL` + RawInput.
- Tracks dX/dY per tick, sub-pixel step distributions, device ID consistency, time-to-shot latencies after a snap.
- Agent doesn't make ban decisions — bins data, ships summaries. Backend ML models score the distributions.
- **Current-build addition:** tracks the kernel-level mouse driver chain. Walks `\Driver\MouseClass`'s device stack. Cheats using kmbox-like hardware or custom mouse drivers show an unusual driver chain. Rolls up into the "mouse-driver block list" section of rules.bin.

### 7.7 — Integrity timer

- Self `.text` + each game module's `.text` + **current-build expansion to system DLLs** (`ntdll`, `kernelbase`, `win32u`).
- Expected hashes baked into rules.bin or delivered in session init.
- Mismatch → max severity.
- Interval is short (every 2s) and **jittered** within a window to defeat scheduling by cheats that hook briefly between ticks.

### 7.8 — Environmental drift worker (`env_worker`)

Current-build addition. Runs on ~30s cadence doing SMBIOS + MAC + disk serial + machine GUID re-reads. Compares against session-init cached values. Any drift flags.

This is the spoof-detector hedge — a spoofer that only patches reads at init time but later system calls read the real values gets caught.

---

## Part 7.5 — Three-component user-mode layout (current build, 2026-12-05)

Byte-level analysis of the current Fortnite EAC install confirms the user-mode is **three distinct components**, not two as earlier revisions suggested:

| Component | File | Role | Signed? | Toolchain / imports |
|-|-|-|-|-|
| Launcher wrapper (`a.dll`) | `EasyAntiCheat.packed`-shape DLL (~36 MB) | Pre-flight checks + service control + game spawn + agent staging. Contains all user-facing error strings + tool blacklist. | YES (Epic Games Inc.) | post-strip stripped; VERSIONINFO leaks no changelist (contrast EOSSDK) |
| Scanner agent (`b.dll`) | `EasyAntiCheat_EOS.dll`-shape DLL (~24 MB) | Heavy scanner logic. Loaded from the service's ciphertext blob at runtime. Contains CA chain refs + game.bin catalog logic. | **NO** (unsigned; cycle 2 META10) | post-strip; **null RSDS GUID**; zero static imports |
| Service / setup | `EasyAntiCheat_EOS.exe` (~1 MB, 32-bit WOW64 `0x14C`) | Installs service, performs TPM attestation (`tbs.dll`), telemetry to Epic via libcurl. PDB `EasyAntiCheat_EOS_Setup.pdb`. | YES (legacy EasyAntiCheat Oy leaf, expired 2026-10-29 but still valid via TSA `DigiCert Timestamp Responder 2026 1`) | 9 DLLs incl `tbs.dll` (TPM) |

The agent DLL (`b.dll`) having **zero static imports** is consistent with a non-loader-visible mapping path — Windows' `LoadLibrary` can't satisfy a DLL with no IAT entries, so whoever brings `b.dll` resident does its own binding. The exports are 5 ordinal-only entries (no names).

The launcher wrapper exports 5 named single-letter functions: `a, b, c, d, e`.

**Signed-stub vs unsigned-scanner split.** The `eac_usermode_<13-digit>.dll` stub detailed in Part 1 is **signed by EasyAntiCheat Oy** (SHA256 `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`). It is a thin IOCTL-forwarding layer. The heavy scanner (`b.dll`) is unsigned and never lands on disk under a stable name. Reversers who only pull the signed `eac_usermode_*` stub off disk will be looking at the arbitrate trampolines, not the scanner.

## Part 7.6 — TLS is TLS 1.2 ONLY (current build, 2026-12-05)

Byte-scan of agent DLL confirms:

TLS 1.2 labels present:
- `master secret`
- `key expansion`
- `client finished`
- `server finished`
- `extended master secret` (RFC 7627)

TLS 1.3 labels ABSENT:
- `tls13`, `derived`, `exporter`, `traffic` — all 0 occurrences

Conclusion: EAC agent speaks **TLS 1.2 only**. No TLS 1.3 support. (TLS 1.2 PRF labels also byte-verified elsewhere in `a.dll`; cycle 2 G014.)

### TLS curves supported (per mbedTLS name list in agent DLL)

```
secp256r1, secp384r1, secp521r1, secp256k1, secp224r1, secp192r1,
brainpoolP256r1, brainpoolP384r1, brainpoolP512r1
```

### Cipher suites supported (mbedTLS-naming convention)

```
TLS-RSA-WITH-AES-128-CBC-SHA / SHA256 / GCM-SHA256
TLS-RSA-WITH-AES-256-CBC-SHA / SHA256 / GCM-SHA384
TLS-ECDHE-RSA-WITH-AES-128-CBC-SHA / SHA256 / GCM-SHA256
TLS-ECDHE-RSA-WITH-AES-256-CBC-SHA384 / GCM-SHA384
TLS-DHE-RSA-WITH-AES-128-CBC-SHA / SHA256 / GCM-SHA256
TLS-DHE-RSA-WITH-AES-256-CBC-SHA / SHA256 / GCM-SHA384
```

NO ChaCha20-Poly1305 suite in agent. TLS implementation is **mbedTLS** (based on the `TLS-RSA-WITH-…` naming convention which is distinct from BoringSSL/OpenSSL `TLS_RSA_WITH_…` format). Prior repo revisions claimed BoringSSL — correction.

### Compression

zstd confirmed in agent DLL — occurrences of zstd magic `0x28B52FFD` near offset `0x233B87`. Used for telemetry body compression (with a shared ~8 KB baked dictionary referenced near the telemetry init path).

## Part 8 — TLS transport + pin check

Statically-linked TLS stack — **mbedTLS** (see Part 7.6 for the byte-level evidence: `TLS-RSA-WITH-…` suite naming, mbedTLS curve-name list, TLS 1.2-only label set). Trusts a small set of certificate SPKI hashes hardcoded in the DLL.

Pin check is wired in as an mbedTLS verify callback (`mbedtls_ssl_conf_verify` → user `f_vrfy`), invoked per-cert during chain validation:

```c
int eac_tls_verify_cb(void* user, mbedtls_x509_crt* crt, int depth, uint32_t* flags)
{
    if (depth != 0) return 0;              // only pin the leaf
    uint8_t spkiHash[32];
    sha256(crt->pk_raw.p, crt->pk_raw.len, spkiHash);   // SPKI SHA256
    for (int i = 0; i < EAC_PIN_COUNT; i++)
        if (!memcmp(spkiHash, g_pinHashes[i], 32)) {
            *flags = 0;                     // clear any cert errors
            return 0;
        }
    *flags |= MBEDTLS_X509_BADCERT_OTHER;
    return MBEDTLS_ERR_X509_CERT_VERIFY_FAILED;
}
```

**To mitm for research:** find the pin callback (xref from `mbedtls_ssl_conf_verify` or by string xref on the mbedTLS error codes), patch the `memcmp` → `mov al, 1; ret` path or short-circuit the callback to `return 0; *flags = 0`. Install your CA, mitmproxy sees cleartext.

### Alternative — the Kaspersky SSL MITM trick

The service does cert pinning so a normal mitmproxy gets ignored. But: Kaspersky's "SSL protection" package installs its own CA as trusted on the machine. Use it:

1. Install Kaspersky with SSL protection enabled (or extract the CA from an existing install).
2. Export Kaspersky's CA cert + private key.
3. Use that CA as the signing CA for mitmproxy.
4. The service accepts certs signed by that CA (because it's in the trust store Kaspersky put it in).
5. mitmproxy sees cleartext.

---

## Part 9 — Backend endpoints

[unverified against current corpus — carried over from prior community notes] The exact query-string parameter values below have not been byte-pulled fresh from the current `b.dll`; they match what prior community reversals reported for the EOS telemetry pipeline and are consistent with Epic's public `datarouter` surface. Host names are the stable part — query strings are the volatile part. Re-pull from a fresh dump before wiring tooling against them.

### Primary

```
POST https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data
  ?AppVersion=1.0.0
  &AppEnvironment=Production
  &UploadType=sdkevents
  &AppID=EOSSDK.AntiCheatExt.Service
  &SessionId=<...>
```

### Secondary / legacy

```
POST https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data
  ?AppVersion=1.0.0
  &AppEnvironment=Production
  &UploadType=eteventstream
  &AppID=easyanticheat
  &SessionId=<...>
```

### Module CDN

```
GET https://modules-cdn.eac-prod.on.epicgames.com/<module>
```

Dynamic auxiliary scanner modules fetched at runtime. See [05 pipe protocol REMOTE_MODULE_LOAD](05-pipe-protocol.md).

### Headers

| Header | Value |
|-|-|
| `Content-Type` | `application/json` |
| `User-Agent` | `Easy Anti-Cheat EOS/1.0.0` |
| `Service` | `1.5.9` |

### Transport

HTTPS. libcurl + schannel + Negotiate strings. Proxy resolution via `WinHttpOpen` / `WinHttpGetIEProxyConfigForCurrentUser` / `WinHttpGetProxyForUrl`.

---

## Part 10 — Telemetry body format

Not a generic JSON serializer. Built by concatenating fixed string fragments in a specific order:

```
{"Events":[
{"EventName":"<...>","Source":"<...>","BuildTime":"<...>",
 "ProductId":"<fortnite product_id>","SandboxId":"<...>",
 "DeploymentId":"<...>","OSName":"<...>","OSVer":"<...>",
 "BuildId":<numeric>}
```

### Field sources

- `ProductId` = the EOS `ProductId` of the game (Fortnite's product ID is Epic-internal; `client_secret` is what matters).
- `OSName` / `OSVer` / `BuildId` = Windows `CurrentVersion` registry keys.
- `SandboxId` / `DeploymentId` = per-title EOS identifiers.

### Compression (current)

Current builds use zstd compression with a shared dictionary baked into the agent DLL (~8 KB blob referenced near telemetry init).

```
header:
  u16 version
  u16 flags
  u32 bodyLen
  u8  msgType
  u8  severity
  u16 reserved

body: zstd-dict(Fields)
  u16 tag
  u16 len
  u8  value[len]
```

---

## Part 11 — Event catalog

Every event name the service may emit. **Reading this catalog is the fastest way to understand what EAC actually flags.**

```
AntiCheat.Generic.TestValue

AntiCheat.Error.Bugcheck
AntiCheat.Error.BugcheckDetailed
AntiCheat.Error.GameTrust                    <- correlates to bans
AntiCheat.Error.GameApplicationError
AntiCheat.Error.IntegrityViolation           <- correlates to bans
AntiCheat.Error.GameHardError
AntiCheat.Error.Launch
AntiCheat.Error.ValidateError                <- correlates to bans
AntiCheat.Error.ServiceUpdateFailed
AntiCheat.Error.GameException
AntiCheat.Error.NetworkProtocol
AntiCheat.Error.Theia                        <- internal state inconsistency
AntiCheat.Error.Undefined

AntiCheat.Warning.ChunkFailure
AntiCheat.Warning.GameTerminationAbnormal
AntiCheat.Warning.AbnormalShutdown
AntiCheat.Warning.BadOSVersion

AntiCheat.Info.DriverInitResult
AntiCheat.Info.DriverInitTime
AntiCheat.Info.DriverUnloadDuration
AntiCheat.Info.SandboxInfo
AntiCheat.Info.SandboxEventInfoFile
AntiCheat.Info.SandboxProcess
```

### Field groupings

- **`GameTrust` / `IntegrityViolation` / `ValidateError`** → enforcement-correlated events. These are the ones you want to see *absent* from your traffic.
- **`Theia`** → internal state inconsistency (driver ↔ agent disagreement). Not a cheat-detection event directly; a self-health event. Correlated with other error-family events it drives correlation.
- **`DriverInitResult` / `DriverInitTime` / `DriverUnloadDuration`** → routine telemetry, baseline-expected.
- **`BadOSVersion` / `ChunkFailure`** → environment anomalies.
- **`SandboxInfo` / `SandboxProcess`** → per-session environment facts.

---

## Part 12 — Current-build telemetry tag list

| Tag | Content |
|-|-|
| `0x0001` | Session id (16 byte GUID) |
| `0x0002` | Timestamp u64 ms since epoch |
| `0x0010` | Flag id u32 |
| `0x0011` | Severity u8 |
| `0x0012` | Flag-specific data |
| `0x0020` | Module info (path + hash + base + size + authenticode signer thumbprint) |
| `0x0021` | VAD info (base + size + protection + type + backing file path) |
| `0x0022` | Thread info (tid + start_addr + state) |
| `0x0030` | CPUID dump (leaves 1, 7, `0x8000000{1,2,3,4}`, `0x40000000`) |
| `0x0040` | Window info (hwnd + class + title + rect + style flags + `has_d3d_swapchain`) |
| `0x0050` | Driver info (name + hash + size + signer + WDAC blocklist state) |
| `0x0060` | Screenshot bytes (image format tag + compressed payload) |
| `0x0070` | Input stats block |
| `0x0080` | Environmental fingerprint (SMBIOS + disk hash + MAC hashes + GPU LUID + machine GUID + TPM EK hash + Windows product id) |
| `0x0090` | Driver chain for mouse/keyboard (ordered names + hashes) |
| `0x00A0` | Kernel callback dump (addr + owning driver hash) |

---

## Part 13 — Severity

| Level | Meaning |
|-|-|
| 0 | Info |
| 1 | Warning |
| 2 | Suspicious |
| 3 | Fatal (flagged for ban) |

### Ban timing reality

Getting a fatal flag does not mean instant ban. Flag gets logged server-side, correlated across sessions. Current-build correlation cadence is daily (used to be weekly), with hard-correlated flag chains triggering near-realtime bans within hours.

Still: "my cheat worked for a week before I got banned" is a normal story.

---

## Part 14 — Flag-ID groupings

| Prefix | Family |
|-|-|
| `0x10xx` | Module / VAD / shellcode / injection |
| `0x11xx` | Thread family |
| `0x12xx` | Handle / API access |
| `0x13xx` | Window / overlay |
| `0x14xx` | Hook / integrity |
| `0x15xx` | Driver / signing |
| `0x16xx` | Process / parent |
| `0x17xx` | Debugger |
| `0x18xx` | VM / hypervisor |
| `0x19xx` | Registry / BCD |
| `0x1Axx` | Input anomaly |
| `0x1Bxx` | Frame-capture overlay |
| `0x1Cxx` | Environmental fingerprint (current-build addition) |
| `0x1Dxx` | Server-pushed auxiliary scanner findings |

---

## Part 15 — Named kernel objects + service-registry state

For observability without touching the kernel, EAC leaves behind:

### Named events

```
Global\EasyAntiCheat_EOSEventDriver
Global\EasyAntiCheat_EOSEventGame
Global\EasyAntiCheat_EOSEventModule
```

Standard Windows named events (`CreateEventW` / `OpenEventW`). Subscribing reveals the driver / game / module heartbeat without any hooking.

### Service-registry state (byte-verified cycle 3 live)

- The kernel service `EasyAntiCheat_EOSSys` **does not exist in the registry at rest** — the driver `.sys` is loaded transiently via `NtLoadDriver` at game launch and torn down afterwards.
- The user-mode service `EasyAntiCheat_EOS` is `WIN32_OWN_PROCESS`, 32-bit (`WOW64=0x14C`), `DEMAND_START`, `LocalSystem`, `PROTECTION_LEVEL=NONE` (not PPL), `SERVICE_SID_TYPE=NONE`, empty `RequiredPrivileges`, empty `FailureActions`, default-inherited ACL. The SCM SDDL carries a non-default `(A;;RPWPRC;;;WD)` ACE granting Everyone `SERVICE_START` + `SERVICE_STOP` + `READ_CONTROL` — this is what lets the Epic Launcher start the service without a UAC prompt.

### Persistent anchors (survive reboot)

Under `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS` (byte-verified cycle 3):

```
ErrRpt_LastInitInfo1   = 0xFFFFF80674450000   ; last driver kernel VA
ErrRpt_LastInitInfo2   = 0x02C57000           ; loaded image size
Attestation\QuoteKeyStatus     = 0x2          ; TPM AIK provisioned
Attestation\QuoteKeyStatusCode = 0x0          ; TPM_RC_SUCCESS
```

Additional `ErrRpt_*` values reflecting last-session state (sandbox id, deployment id, game-state, unload duration, crash-exit metadata) are written under the service key and survive a game-level uninstall of Fortnite — useful ground truth for trace cleanup.

The Win11 `AppCompatCache` (10ts format, cycle 3 live showed 567 entries on the reference host) is a passive SYSTEM-readable cross-reboot evidence surface EAC can mine at next launch.

---

## Part 16 — Trust-score model (how EAC decides what runs on YOUR machine)

The score itself is server-side. The driver and service **feed** it. The feedback loop is which handlers fire on your next session.

### Three inputs

**1. Certificate trust state of the machine**

Driver walks Windows trust stores + Wintrust policy plumbing. See [02 kernel driver Part 10](02-kernel-driver.md#part-10--the-46-module-manifest-plaintext-tags) for the module manifest.

Operationally:
- Every signed driver on your machine is a data point.
- Signed cheat drivers from 2016 with leaked/revoked certs show up as trust-positive but fingerprint-negative.
- A fresh clean Windows install with only Microsoft + major vendor signers has the highest baseline trust.
- A machine with many third-party / unknown signers has lower baseline trust.

**2. TPM attestation**

EAC captures the TPM endorsement key, requests PCR quotes signed by the AIK (Attestation Identity Key), binds the attestation to the EAC session id. Byte-verified cycle 3: `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS\Attestation\QuoteKeyStatus = 0x2` + `QuoteKeyStatusCode = 0x0` (TPM_RC_SUCCESS) — the AIK is provisioned and quote operations are succeeding on the reference host. The `tbs.dll` import on `EasyAntiCheat_EOS.exe` is the implementation surface.

[unverified against current corpus — carried over from prior community notes] The specific `Tpm\PlatformQuoteKeys` / `EacQuoteKey` / `AttestationKey` sub-paths have not been re-walked on the current build.

Operationally:
- Quotes are **cryptographically bound to physical TPM state.** A running hypervisor / tampered boot changes the PCR values → different quote → anomaly.
- The HWID isn't "just a text string" anymore when TPM attestation is in play. It's a cryptographic proof of boot state.

**3. Per-handler feature flags (the live-rotation dial)**

The flattened command dispatcher at `0x18C0E6 – 0x18FE5D` ([02 kernel driver Part 2.e](02-kernel-driver.md#2e--flattening--selector--kill-switches-feature-flags)) implements a per-handler feature-flag bit. **The feature-flag byte comes from the request record.** The request record is pushed from server-side to the driver per session. **The backend decides per-session which handlers fire.**

### What this means for "bypassing" EAC

If you bypass one check, you haven't bypassed the system. **The backend just rotates a flag.**

Consider: you build a spoofer that defeats `NtfL` (load-image notify). First session, `NtfL` fires, finds nothing suspicious. The backend's correlation model notices "this machine had many driver loads in previous sessions, but none now — anomaly." Next session, the backend sets a flag turning on `SmBf` (SMBIOS fingerprint) with more granular checks + `WfpC` (WFP callouts) for network-level correlation. You might not even notice because you successfully defeated `NtfL`.

This is why "my cheat works, I tested it" doesn't mean "I'm safe." **What ran on your test session is not what will run on your next session.**

---

## Part 17 — Operational signals

### Normal session baseline

- Low event volume (maybe 5-20 events over a match).
- Mostly `DriverInitResult`, `DriverInitTime`, `SandboxInfo`, `DriverUnloadDuration`.
- No `IntegrityViolation` / `GameTrust` / `ValidateError`.

### Elevated-scan session (you're being correlation-mapped)

- Higher event volume (50-200+ per match).
- Multiple `IntegrityViolation` or `GameTrust` events.
- More granular `SandboxInfo` / `SandboxProcess` events (per-process reporting rather than per-session summaries).
- Higher-detail HWID collection.
- Possibly: domain / IP rotation observed in your outbound DNS logs.

### Pre-ban-wave session

- `IntegrityViolation` or `GameTrust` becomes near-constant.
- Session cuts short or gets disconnected with a soft error.
- Game crashes under what-looks-like-innocent conditions.
- Matchmaking into shadow-ban queue.

### Signal priority

Direct observation from EAC-driver reversal:

> If you see high scan activity plus more / fuller HWID collection, your software might be flagged and they're just mapping out the userbase for a ban wave.

### Timeline

| Phase | Duration | Observable |
|-|-|-|
| Clean baseline | Normal | Few events, no error-family |
| Suspicion phase | Days | `IntegrityViolation` starts appearing |
| Collection phase | Weeks–months (never under 1 week for new drivers) | Scan activity rises, HWID collection broadens |
| Correlation complete | — | Backend has enough data |
| Ban wave | Instant once triggered | Hard ban or HWID ban |

---

## Part 18 — Driver ↔ service frame protocol

[unverified against current corpus — carried over from prior community notes] Every offset and magic value in this section was pulled from an earlier driver build. The current driver (TimeDateStamp `0x6AFBE7DD` = 2026-11-17 05:36:29 UTC) has not been refingerprinted against this layout by the current corpus cycles. Expect per-build drift on the specific VAs; the overall big-endian-payload / little-endian-envelope split has been structurally stable across EAC versions and is the piece most likely to survive.

Lives at the very beginning of the driver's `.text` (`0x1000 – 0x1200`) and in a couple of RAW gap functions.

### Byte-order split

Envelopes are **little-endian dwords**. Payload values inside are **big-endian**. Watch this — the split cost the original researcher an evening.

### Container init (`0x1020 – 0x1099`)

- Magic dwords: `{1, 2, 1, 0x6C}` — built on the stack at runtime; **you won't find it raw in the file**.
- Min size: `0x50`.
- Data starts at `ctx+0x50`.
- Cap = `size - 0x50`.
- State byte at `+0x40`.
- Flags at `+0x44` (low nibble = op class).
- List head at `+0x48`.

### Push wrapper: `0x1150 – 0x11FA`

### Big-endian value accessors

```
0x53A0  read u8
0x53F0  read u16 BE (rol ax, 8)
0x54A0  write u32 BE (bswap)
0x54F0  read u32 BE (bswap)
```

### Envelope writer (RAW gap, no unwind): `0x24F360 – 0x24F3AF`

```
writes:  [dst+0x00] = type       (1..5, or 0)
         [dst+0x04] = class      (>= 2, or == 2 when type == 0)
         [dst+0x08] = 0x378      (fixed marker, 888)
error:   0x80100004 on invalid args
success: returns 0x100000
```

### Error space

```
Container:    0x80004, 0x80005, 0x80007, 0x80012, 0x80016
Marshalling:  0x90005 (null), 0x90006 (truncation)
```

### Observed pushed message size

`0x17A` bytes.

---

## Part 19 — Anti-debug checks (continuous, not just init)

EAC runs all of these continuously throughout the agent's lifetime.

| Check | Mechanism |
|-|-|
| `PEB.BeingDebugged` | Classic. Still checked. |
| `NtGlobalFlag` | Heap debug flags set → debugger |
| Heap flags | Same idea, different place |
| `ProcessDebugPort` | `NtQueryInformationProcess`; nonzero port → debug |
| `ProcessDebugFlags` | Same; zero → debug |
| `ProcessDebugObjectHandle` | Same; nonzero → debug |
| HWBP | `GetThreadContext` → `Dr0..Dr3` nonzero |
| rdtsc timing | Delta between two nop sequences; too large = being single-stepped |
| Kernel debugger | `NtQuerySystemInformation(SystemKernelDebuggerInformation)` |
| `ThreadHideFromDebugger` consistency | Hidden flag set but debug port still showing → inconsistent debug state |
| `ProcessInstrumentationCallback` | New in current — zero means nobody has the kernel-callback instrumentation hook |

Each check nudges a cumulative suspicion score. No single check is a ban on its own.

---

## Part 20 — Anti-VM checks

| Check | Mechanism |
|-|-|
| CPUID 0x1 ECX bit 31 | Hypervisor-present bit |
| CPUID 0x40000000 brand | `VMwareVMware`, `KVMKVMKVM\0\0\0`, `Microsoft Hv`, `XenVMMXenVMM`, `VBoxVBoxVBox`, `QEMU\0\0\0\0\0\0\0\0`, `TCGTCGTCGTCG`, `bhyve bhyve ` |
| Registry probes | VMware Tools, VBox Guest Additions, Hyper-V Integration Services, Parallels Tools |
| Device probes | `\\.\VBoxMiniRdrDN`, `\\.\pipe\VBoxTrayIPC`, `\\.\vmci`, `\\.\prl_pci` |
| MAC prefix | `00:05:69`, `00:0C:29`, `00:50:56` (VMware); `08:00:27` (VBox); `00:03:FF` (Hyper-V); `00:1C:42` (Parallels) |
| Timing | CPUID cost under virtualization vs native. rdtsc delta across a cpuid, compared against cached native baseline. |
| **APIC ID topology** | Current — real hardware APIC IDs have expected topology; many hypervisors return 0 or linear sequences. Anomalous topology flags. |
| **CPUID leaf 0x16 frequency** | Current — must return nonzero on real modern hardware. Many hypervisors return zeros. |

None fire immediately. Score accumulates. Backend decides.

---

## Part 21 — Correctness checklist

Specific values to pull from your own binaries:

- [ ] Agent build string (`EAC_YYYY_MM_DD` in `.rdata`)
- [ ] Session cookie XOR
- [ ] Pin hash set (count + SHA256 values)
- [ ] Rules.bin root key location
- [ ] Rules.bin signing public key location
- [ ] Zstd dictionary location (~8 KB blob near telemetry init)
- [ ] Event-name catalog (should match the list above ± version-rotations)
- [ ] Flag-ID numeric values
- [ ] Telemetry endpoint hostnames
- [ ] List of modules the integrity timer hashes
- [ ] List of modules the hook detector compares against

When all filled in, this doc plus your constants is a complete agent reversal for YOUR build.

---

**Next:** [05 — Pipe protocol](05-pipe-protocol.md)
