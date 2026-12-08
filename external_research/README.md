# external_research/

Third-party reversal corpora, public PoCs, and documentation of other researchers' work on EAC / EAC-EOS / Fortnite anti-cheat and adjacent anti-cheat bypass patterns. Everything here is **external to Sam's own reversal** — kept for cross-reference, technique catalog, and gap-analysis against `FORTNITE_EAC_COMPLETE.md`.

> **Note:** A previous entry `fortnite-ac-reversal/` was removed from this folder. That corpus turned out to be Sam's own older research pass, not third-party. It has been repatriated:
> - 5 PoCs → `../pocs/` (first-class placement with its own README)
> - 16 docs + `analysis/` subdir → `../source_mds/older_pass/`
> - 2 `original/` txts → `../source_data/older_research/`
> - Old root README → `../source_mds/older_pass/_old_root_README.md`

---

## Contents

### 1. `eac-eos-fortnite-analysis-UC/` — [UC-released external reversal, 7 docs + 50+ scripts + sample tree]

Scope: Independent reverse-engineering of EAC-EOS with heavy script-based analysis (Unicorn emulation + static deobfuscation). Author credits Gemini 4 Hydrogen.

**7 docs:**
- `00_Sample_Inventory.md` — SHA-256 pinning of every component
- `01_Boot_and_IPC_Architecture.md` — bootstrapper → service → driver → game chain
- `02_Driver_Obfuscation_and_Devirt.md` — VMProtect layout + r12 cage
- `03_Kernel_Callbacks_and_Enforcement.md` — callback inventory + enforcement ladder
- `04_DMA_HWID_and_Hardware_Telemetry.md` — hardware fingerprint surface
- `05_Usermode_Agent_EOS_and_Protocol.md` — EOSSDK touchpoints + protocol
- `06_Complete_Detection_Catalog_and_Flows.md` — 14 injection detections + flows

**50+ scripts under `scripts/`:**
- `emulation/` — Unicorn-based: `devirt_trace.py`, `fast_trace.py`, `trace_eac_driver_blocks.py`, `trace_eac_driver_full.py`, `probe_eac_crash.py`, `trace_eac_step.py`, `debug_eac_div.py`, etc.
- `static/` — IDA-style: `analyze_driver.py`, `deobfuscate_sys.py`, `devirt_sys_full.py`, `dis_eac_resolver.py`, `extract_tables.py`, `inspect_resolver_full.py`, `map_functions.py`, `resolve_apis.py`, `dump_sys_rdata.py`, etc.
- `unpacking/` — `deep_inspect_usermode.py`, `inspect_unpacked_eac.py`

**Samples tree:**
- `01_Service_and_Driver/service.log`
- `02_Game_Launchers_and_SDK/FortniteBootstrapper.ini`
- `03_Game_EasyAntiCheat_Folder/` — full real-game dir: `Certificates/base.cer + runtime.conf`, `DefaultSettings.json`, `Settings.json`, `SplashScreen.png`, 17 `Localization/*.cfg`, 3 `Licenses/*`
- `04_Cached_Runtime_Module_prod-fn/anticheatlauncher.log + easyanticheat_x64.eac.metadata`
- `Unpacked_EAC/EasyAntiCheat_EOS.deobf.asm` — deobfuscated driver assembly

**Why kept:** Independent second-opinion reversal with a different toolchain (Unicorn-heavy vs VMPLift-heavy). Cross-validates master MD findings.

---

### 2. `hd2mem-bypass-pattern/` — [Helldivers 2 VBS/HVCI toggle kit, pattern-only]

Scope: PowerShell-based kit that disables VBS / HVCI / Credential Guard / VulnerableDriverBlocklist via BCD + registry to allow an unsigned custom driver to load. Different game, **same anti-cheat bypass pattern** EAC-protected titles face.

**Files:**
- `1-PREPARE.cmd` + `.ps1` — disables protection + prompts reboot
- `2-MEMORY.cmd` + `.ps1` — starts memory console session
- `3-RESTORE.cmd` + `.ps1` — reverses toggles from snapshot JSON
- `hd2mem.exe` — the actual memory console (SHA-256 `75F4AD7974F5AE269CF7757CB2FA64BEAF596704F95EC7AD18E39B60E291F1B1`)
- `lib/` — 7 PowerShell libs: `Start-Session.ps1`, `Protection-State.ps1`, `Pipe-Broker.ps1`, `Broker-Reliability.ps1`, `Broker-Storage.ps1`, `Memory-Console.ps1`, `Session-Lifecycle.ps1`
- `README.md` + `RECOVERY.md` + `SHA256SUMS.txt`

**Why kept:** The toggle sequence (`bcdedit /set hypervisorlaunchtype off`, `DeviceGuard\EnableVirtualizationBasedSecurity=0`, `DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity\Enabled=0`, `LSA\LsaCfgFlags=0`, `CI\Config\VulnerableDriverBlocklistEnable=0`) is the canonical "allow unsigned driver" recipe that applies to **any Windows machine with VBS + HVCI enabled**, including EAC-protected ones that require a custom kernel component. Documented in `FORTNITE_EAC_COMPLETE.md §22`. Snapshot/restore architecture is also the reference implementation for safe toggling.

---

### 3. `hendev75-fortnite-linux-cheat.md` — [documentation only, no source]

Scope: Standalone documentation of `github.com/hendev75/fortnite-linux-cheat` — a Linux-Proton external cheat for Fortnite 44.00. Covers **why it's undetected** (zero ptrace, zero injection, kcore + pagemap read path, XTest input injection) and where EAC-Linux would need to extend detection to catch it.

**Why documented but source not vendored:**
- Sam asked for the anti-cheat angle, not the cheat itself
- The repo is the canonical public demonstration of the "LSM-hook-gap external" class — valuable for defender research
- Cross-reference with `FORTNITE_EAC_COMPLETE.md §18 Linux EAC v2 port` which lists EAC-Linux's current LSM hook set — this cheat exploits a gap in that set

---

### 4. `notes/` — [UC thread captures]

- `uc_thread_hwid_detection.txt` — UnknownCheats thread "Research on EAC how it detects, and send information to determine HWID" (29 KB thread capture)
- `uc_hd2mem_thread.txt` — UC thread capture related to the hd2mem bypass pattern (16 KB)

**Why kept:** Primary-source community discussion attached to the technical corpora above. Low-signal per byte but occasionally resolves unclear architecture claims.

---

## Overall placement rationale

Everything in `external_research/` is **not Sam's work** and is kept purely for cross-reference. The master `FORTNITE_EAC_COMPLETE.md` at the repo root cites findings from these sources when they refined or confirmed Sam's own reversal. If a conflict ever surfaces, Sam's binaries + `source_mds/` + `source_data/` are ground truth; external sources are secondary evidence.

### Deletion candidate audit

Every item here passed the keep-test:

| Item | Why keep |
|-|-|
| `eac-eos-fortnite-analysis-UC/` | Independent toolchain → cross-validation of key claims |
| `hd2mem-bypass-pattern/` | Canonical VBS/HVCI toggle recipe for any EAC-adjacent Windows target |
| `hendev75-fortnite-linux-cheat.md` | Documents an active EAC-Linux detection gap — defensive research value |
| `notes/*.txt` | Primary-source community evidence trail |

**Nothing in this folder is uncategorized trash.** If anything was found to be low-value marketing/noise, it was removed before this index was written.
