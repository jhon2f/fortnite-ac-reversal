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
