# EasyAntiCheat (EAC) Complete Technical Dossier

**Target:** EasyAntiCheat_EOS (Fortnite integration)
**Date:** 2026-12-05
**Status:** Verified via static analysis, live ETW/ProcMon capture, network decryption, and LiveKD kernel dump.

---

## 1. Executive Summary

EasyAntiCheat_EOS is Epic Games' kernel+user anti-cheat system. It consists of:
- A **Windows service** (`EasyAntiCheat_EOS.exe`) that manages the driver.
- A **kernel minifilter driver** (`EasyAntiCheat_EOS.sys`) that monitors file I/O and provides an IOCTL interface.
- A **user-mode module** (`eac_usermode_<random>.dll`) injected into the game and into `lsass.exe`.
- A **per-game bootstrapper** (`FortniteClient-Win64-Shipping_EAC_EOS.exe`) that downloads/updates the module and launches the game.

EAC collects hardware identifiers from the PnP registry tree, monitors process/file/registry activity, and reports to Epic's backend. HWID bans are enforced server-side after fingerprint comparison.

---

## 2. Architecture

```
+-------------------------------------------------------------+
|                        Epic Backend                         |
|  (datarouter, account, social-ban, modules-cdn, game srv)   |
+-------------------------------------------------------------+
                              ^
                              | HTTPS/TLS
+-------------------------------------------------------------+
|  User Mode                                                  |
|  FortniteClient-Win64-Shipping.exe (game + EAC module)      |
|  EasyAntiCheat_EOS.exe (service)                            |
|  lsass.exe (eac_usermode_<random>.dll injected)             |
+-------------------------------------------------------------+
                              | IOCTL / ALPC / shared memory
+-------------------------------------------------------------+
|  Kernel Mode                                                |
|  EasyAntiCheat_EOS.sys (minifilter + device + callbacks)    |
+-------------------------------------------------------------+
```

### 2.1 Components

| Component | Path | Role |
|---|---|---|
| Service | `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe` | Service control, driver load, certificate validation |
| Driver | `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys` | Minifilter, device object, IOCTL handler |
| Bootstrapper | `FortniteClient-Win64-Shipping_EAC_EOS.exe` | Downloads module, starts game |
| User-mode module | `C:\Windows\System32\eac_usermode_<random>.dll` | Injected into game and lsass |
| Game EAC config | `...\FortniteGame\Binaries\Win64\EasyAntiCheat\` | Settings, certificates, localization |

### 2.2 User-mode injection (verified)

`tasklist /m eac_usermode*` while Fortnite is running:

```
Image Name                     PID Modules
lsass.exe                      904 eac_usermode_1038365159631.dll
```

- EAC injects `eac_usermode_<random>.dll` into `lsass.exe` (SYSTEM process).
- This gives EAC SYSTEM privileges to enumerate kernel modules and detect loaded cheat/spoofer drivers.
- Multiple historical DLL copies persist in `C:\Windows\System32\` with different random suffixes.

### 2.3 Runtime agent worker threads

| Worker | Cadence | Function |
|---|---|---|
| `scan_worker` | ~2s, rotating `tick & 7` | VAD/LDR diff, threads, handles, modules, drivers, callbacks, hooks |
| `pipe_worker` | Blocking overlapped I/O | Receives `EACP` frames and dispatches opcodes |
| `telemetry_worker` | Batched | Compresses/encrypts reports for the EOS backend |
| `integrity_worker` | ~2s jittered | Hashes itself, game `.text`, and system DLLs |
| `input_worker` | Continuous | Mouse/keyboard hooks and input-distribution telemetry |
| `capture_worker` | Server-gated | DXGI OutputDuplication / Win32 Graphics.Capture screenshots |
| `env_worker` | ~30s | SMBIOS, MAC, disk serial, and MachineGuid drift checks |

**Named pipe:** `\\.\pipe\EasyAntiCheat_<session-guid>`
- Message mode, overlapped I/O, remote clients rejected.
- Frame magic: `EACP`.
- `SESSION_AUTH` derives a session cookie used to XOR `DeviceIoControl` codes.

**Shared memory:** `Global\EasyAntiCheat_EOSBin` — 96 MiB pagefile-backed section created by the service.

---

## 3. Launch Flow

### 3.1 Process chain (verified via ETW)

```
EpicGamesLauncher.exe
  └── FortniteBootstrapper.exe
        └── FortniteLauncher.exe
              └── FortniteClient-Win64-Shipping_EAC_EOS.exe
                    └── FortniteClient-Win64-Shipping.exe
```

- `EasyAntiCheat_EOS.exe` is started by `services.exe` as a Windows service.

### 3.2 Bootstrapper sequence (verified via `anticheatlauncher.log`)

1. Reads `EasyAntiCheat\Settings.json`.
2. Connects to `https://modules-cdn.eac-prod.on.epicgames.com/modules/prod-fn/<deploymentId>/win64`.
3. If module is current (HTTP 304), proceeds; otherwise downloads update.
4. Initializes EAC module in-game.
5. Waits for game window to become visible.
6. Returns exit code on game termination.

---

## 4. Static Analysis

### 4.1 User-mode module devirtualization

- **Status:** 100% complete (13,774/13,774 chains).
- Tools: `scale_devirt.py`, `xref_detection_to_chains.py`.
- Outputs: coverage, xref, cluster, cpu_fault, byte_verify documentation.

### 4.2 Driver packing

- Driver contains a 42 MB unnamed executable section at VA `0x38D000`.
- `FLT_REGISTRATION` is constructed dynamically in `DriverEntry`; static pattern search fails.
- Offsets below were recovered from a live kernel dump, not static .data.

### 4.3 Driver VMP semantic lift

A working VMPLift + Unicorn pipeline now recovers operation streams for the critical driver paths:

| Path | Steps | Classified | Unknown |
|---|---:|---:|---:|
| IOCTL dispatcher (`0x140433822`) | 27 | 26 | 0 |
| FLT PreOperation (`0x1403F55B7`) | 21 | 20 | 0 |
| Custom `0xFF` body (`0x14038D940`) | 18 | 17 | 0 |

- Result summary: `VMP_LIFT_RESULTS.md`.
- Operation streams: `extract/vmplift_ioctl_devirt/`, `extract/vmplift_flt_devirt/`, `extract/vmplift_0ff_devirt/`.
- Per-instruction summaries: `VMP_HANDLER_SEMANTICS.md`, `VMP_FLT_HANDLER_SEMANTICS.md`, `VMP_0FF_HANDLER_SEMANTICS.md`.
- Direct per-handler path classification: `IOCTL_HANDLER_PATHS.md`.
- Native helper usage per handler: `IOCTL_HELPER_MAP.md` — corroborates `READ_MEM`/`GET_VAD`/callback/hash-query shapes.
- Semantic corroboration table: `IOCTL_SEMANTIC_CORROBORATION.md`.
- Recovered state-transition pseudocode: `IOCTL_DISPATCHER_PSEUDOCODE.md`, `FLT_PREOP_PSEUDOCODE.md`, `FLT_0FF_PSEUDOCODE.md`.
- Native `0x22E047` parser: `IOCTL_22E047_WALKER.md` — 11/11 controlled execution checks verify section lookup and address/VirtualSize outputs; its indirect image resolver and natural caller remain unresolved.
- a.dll decryptor entry (`0x1800545AA`): **19/19 operations classified, 0 unknown**; see `ADLL_DECRYPTOR_LIFT.md`.
- DriverEntry initialization is still incomplete; it loops on synthetic input. See `docs/RESEARCH_LOG.md` §6.15.

---

## 5. Detection Vectors

### 5.1 Explicitly blocked software (verified)

| Software | Error | Resolution |
|---|---|---|
| WinPmem / MemProcFS | `Please close WinPmem before starting the game` | `sc stop pmem` / reboot |
| Renamed/debug drivers | `Please unload <random> before starting the game` | Unload driver / reboot |

### 5.2 ProcMon compatibility

- ProcMon **can** run alongside EAC.
- EAC does not explicitly block ProcMon.
- ProcMon's minifilter (`PROCMON25`) loads at altitude `385200`.

### 5.3 LiveKD compatibility

- LiveKD `-ml` successfully created a live kernel dump while EAC was loaded.
- No launch block observed.
- **Note:** LiveKD is present in the pre-flight blacklist. It worked because it was started after EAC initialization; launching it before the game may be refused.

### 5.4 Detection flag taxonomy

| Prefix | Detection family |
|---|---|
| `0x10xx` | Module / VAD / shellcode / injection |
| `0x11xx` | Thread anomalies |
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
| `0x1Cxx` | Environmental fingerprint drift |
| `0x1Dxx` | Server-pushed scanner |

**Severity levels:**
- `0` — info/baseline.
- `1` — soft warning; lowers trust score.
- `2` — hard flag; deferred action or kick.
- `3` — fatal violation; immediate termination + HWID correlation.

### 5.5 Pre-flight security checks

| Check | Trigger |
|---|---|
| OS floor | Rejects builds older than Windows 10 22H2 |
| Architecture | Rejects ARM64 / 32-bit WOW64 |
| Safe Mode | Rejects clean-boot states |
| Path safety | Rejects UNC, case-sensitive directories, `.local` redirection, EFS |
| DSE | Rejects test-signing / patched `g_CiOptions` |
| Kernel debug | Rejects `KdDebuggerEnabled` |
| DTrace | Rejects active kernel DTrace |
| Driver Verifier | Rejects active verifier |
| Boot integrity | Rejects patched boot loader / modified ntoskrnl/securekernel/hvix64/hvax64 |
| Secure Core | May require HVCI / Secure Boot / IOMMU |
| Driver blacklist | Rejects unsigned, deleted, or known vulnerable/cheat drivers |

### 5.6 Continuous anti-debug and anti-VM

**Anti-debug vectors:** PEB `BeingDebugged`, `NtGlobalFlag`, heap flags, `ProcessDebugPort`, `ProcessDebugFlags`, `ProcessDebugObjectHandle`, DR0–DR3 hardware breakpoints, RDTSC single-step delta, kernel debugger state, `ThreadHideFromDebugger` consistency, `ProcessInstrumentationCallback`.

**Anti-VM vectors:** CPUID hypervisor bit and brand, guest-addition registry keys, VM device/pipe probes, MAC OUI prefixes, APIC topology, CPUID frequency, timing baselines.

### 5.7 Memory and injection scanners

- Cross-check `EPROCESS.VadRoot` against `PEB->Ldr`.
- Detect manual-mapped/unlinked images and deleted backing files.
- Detect transient executable pages and high-entropy executable VADs.
- Inspect thread start addresses and APC state for shellcode loaders.
- User-mode stub hooks eight `Nt*VirtualMemory` APIs and reports through IOCTL `0x22E043`.

### 5.8 Enforcement pipeline

1. Detection surfaces normalize events into tags/severity.
2. Kernel ring buffer + shared memory + named pipe carry events to the user-mode agent.
3. Telemetry is compressed (Zstd) and signed/encrypted for Epic's backend.
4. Server computes trust score and cross-session correlation.
5. Enforcement escalates through kick, soft/shadow restrictions, hard ban, and HWID ban.

**Detailed source:** `UC_CROSSCHECK_NEW_FINDINGS.md` and `more ac/eac-eos-fortnite-analysis-main_[unknowncheats.me]_/eac-eos-fortnite-analysis-main/docs/06_Complete_Detection_Catalog_and_Flows.md`.

---

## 6. HWID Fingerprinting

### 6.1 Collection method

EAC reads device properties directly from the PnP registry tree:
- `HKLM\System\CurrentControlSet\Enum\<bus>\<device>\<instance>\Properties\{GUID}\<index>`

**Property GUIDs:**
- `{b3f8fa53-0004-438e-9003-51a46e139bfc}` = `DEVPKEY_Device_InstanceId`
- `{d1885396-39d8-4777-bcff-5e3241483416}` = `DEVPKEY_Device_HardwareIds`

### 6.2 Devices queried (verified via ProcMon)

| Device | Registry path example |
|---|---|
| GPU | `Enum\PCI\VEN_10DE&DEV_1F06&SUBSYS_373C1462&REV_A1\...` |
| Chipset | `Enum\PCI\VEN_1022&DEV_1483&SUBSYS_12341022&REV_00\...` |
| Monitor | `Enum\DISPLAY\ACR0959\...` |
| Audio | `Enum\HDAUDIO\FUNC_01&VEN_10EC&DEV_0892...` |
| USB/HID | `Enum\USB\VID_1038&PID_184C...`, `Enum\HID\VID_1038...` |
| CPU | `Enum\ACPI\AUTHENTICAMD...` |

### 6.3 Other fingerprint sources

- `HKLM\HARDWARE\DESCRIPTION\System\BIOS`
- `HKLM\System\CurrentControlSet\Control\Nls\CustomLocale` / `ExtendedLocale` (anti-VM locale checks)
- `HKLM\System\CurrentControlSet\Services\nvlddmkm\State\DisplayDatabase` (monitor EDID)
- `HKLM\System\CurrentControlSet\Services\Tcpip\Parameters\Interfaces` (network config)

### 6.4 Persistence

- EAC install GUID in `%APPDATA%\EasyAntiCheat\<guid>` survives game uninstall.
- `anticheatlauncher.log` retains session history.

---

## 7. Network Protocol

### 7.1 Key endpoints

| Hostname | Purpose |
|---|---|
| `modules-cdn.eac-prod.on.epicgames.com` | EAC module updates |
| `datarouter.ol.epicgames.com` | Telemetry ingestion |
| `api.epicgames.dev` | EOS SDK telemetry |
| `account-public-service-prod.ol.epicgames.com` | OAuth/account verification |
| `social-ban-public-service-prod.ol.epicgames.com` | Ban checks |
| `mcp-gc.live.fngw.ol.epicgames.com` | Matchmaking |
| `gc.svc.live.fngw.ol.epicgames.com` | Game coordinator |
| AWS EC2 (e.g., `3.237.168.28`) | Game servers |

### 7.2 Telemetry format

- Endpoint: `POST /datarouter/api/v1/public/data`
- Content-Type: `application/json`
- Body: `{"Events":[{"EventName":"...","DateOffset":"...","GameSessionID": "REDACTED",...}]}`

**Key events:**
- `Core.PlayerKicked` with `KickReason: PartyKickPlayerCheating`
- `Core.Disconnect` with `Reason: Kicked`
- `Launcher.MachineStats` / `Launcher.HardwareInfo` / `Launcher.PlatformInfo`
- `Core.DriverCacheInformation`

### 7.3 TLS decryption

- `SSLKEYLOGFILE` support works; session keys can be logged to `sslkeys.log`.
- `tshark -o tls.keylog_file` decrypts traffic.

---

## 8. File System Layout

### 8.1 Installed files

```
C:\Program Files (x86)\EasyAntiCheat_EOS\
  EasyAntiCheat_EOS.exe
  EasyAntiCheat_EOS.sys

C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\
  settings.json
  SplashScreen.png
  Localization\en_us.cfg
  Certificates\base.bin
  Certificates\base.cer
  Certificates\runtime.conf
```

### 8.2 Runtime files

```
C:\Windows\System32\eac_usermode_<random>.dll
C:\Users\<user>\AppData\Roaming\EasyAntiCheat\
  <install-guid>\
  prod-fn\<deployment-id>\
    anticheatlauncher.log
    anticheatlauncher-backup-*.log
    easyanticheat_x64.eac.metadata

C:\Windows\SysWOW64\config\systemprofile\AppData\Roaming\EasyAntiCheat\
  service.log
```

---

## 9. Registry Layout

### 9.1 EAC-specific keys

- `HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOSSys`
- `HKLM\SOFTWARE\Microsoft\SystemCertificates\...` (certificate validation)

### 9.2 High-value monitoring targets

- `HKLM\System\CurrentControlSet\Enum\...` (HWID)
- `HKLM\System\CurrentControlSet\Control\Nls\...` (anti-VM)
- `HKLM\HARDWARE\DEVICEMAP\VIDEO`
- `HKLM\System\CurrentControlSet\Control\UnitedVideo\CONTROL\VIDEO\...`

---

## 9A. Ban and Enforcement Taxonomy

### 10.1 EOS reason codes

| Value | Reason | Meaning |
|---:|---|---|
| `0` | `EOS_ACCCAR_Invalid` | unset |
| `1` | `EOS_ACCCAR_InternalError` | AC-internal fault |
| `2` | `EOS_ACCCAR_InvalidMessage` | malformed protocol message |
| `3` | `EOS_ACCCAR_AuthenticationFailed` | client failed AC authentication |
| `4` | `EOS_ACCCAR_NullClient` | client missing/never registered |
| `5` | `EOS_ACCCAR_HeartbeatTimeout` | client stopped reporting |
| `6` | `EOS_ACCCAR_ClientViolation` | client-side detection fired |
| `7` | `EOS_ACCCAR_BackendViolation` | server-side correlation convicted |
| `8` | `EOS_ACCCAR_TemporaryCooldown` | short punitive cooldown |
| `9` | `EOS_ACCCAR_TemporaryBanned` | timed ban |
| `10` | `EOS_ACCCAR_PermanentBanned` | permanent ban |

**Key distinction:** `ClientViolation` is a local detection; `BackendViolation` is a server-side conviction based on data the client never sees.

### 10.2 Ban scopes

1. **Session action** — kick from current match; no persistent mark.
2. **Account ban** — EOS/Epic account barred from matchmaking; timed or permanent.
3. **HWID ban** — hardware composite barred regardless of account.
4. **Restricted/shadow matchmaking** — community-reported, not officially documented for Fortnite/EAC.

### 10.3 Current Epic enforcement policy

- First-time cheating offense: **one-year matchmaking ban**.
- Second offense: **lifetime ban**.
- Tournament cheating: one-year matchmaking ban + permanent tournament ban.
- PC competitive play requires TPM 2.0 + Secure Boot.

### 10.4 Verified kick telemetry

The decrypted client DataRouter capture contains one record with:
```json
"EventName": "Core.PlayerKicked",
"KickReason": "PartyKickPlayerCheating"
```
This proves a cheating-labelled host-game kick event, not the triggering check,
EOS numeric reason, account/HWID scope, duration, or backend decision. No dynamic
trace currently joins an EOS callback to this event.

**Source:** `BAN_KICK_CLIENT_VISIBLE_MAP.md`; reproducible sanitized audit:
`python extract/audit_ban_kick.py`. Enum values in §10.1 are from Epic's public
API contract, not byte-carved enum strings.

---

## 10. Kernel Driver

### 10.1 Minifilter registration

| Field | Value |
|---|---|
| Filter name | `EasyAntiCheat_EOSSys` |
| Altitude | `327530` (FSFilter Anti-Virus range) |
| Instances | 14 (all volumes + `\Device\Mup`) |
| Driver base | `0xFFFFF80674450000` (live) |

### 10.2 FLT_REGISTRATION callbacks

| Callback | Offset |
|---|---|
| `FilterUnload` | `+0x248068` |
| `OldDriverUnload` | `+0x1D67F5` |
| `PreVolumeMount` | `NULL` |
| `PostVolumeMount` | `NULL` |
| `InstanceSetup` | `NULL` |

**Operation callbacks:**

| MajorFunction | PreOperation | PostOperation |
|---|---|---|
| `IRP_MJ_CREATE` | `+0x24809A` | `NULL` |
| `IRP_MJ_SET_INFORMATION` | `+0x24809A` | `NULL` |
| `0xFF` (custom/private major function) | `+0x2480E4` | `NULL` |

### 10.3 Device and IOCTL

**Device:** `\Device\EasyAntiCheat_EOS`
- Type: `FILE_DEVICE_UNKNOWN` (0x22)
- Secure open enabled

**Dispatch table:**

| IRP | Handler |
|---|---|
| `IRP_MJ_CREATE` | `+0x1D48EE` |
| `IRP_MJ_CLOSE` | `+0x1D48EE` |
| `IRP_MJ_DEVICE_CONTROL` | `+0x1D4985` |
| Others | `nt!IopInvalidDeviceRequest` |

**IOCTL interface:**
- User-mode module calls `DeviceIoControl` on `\\.\EasyAntiCheat_EOS`.
- 15 IOCTL codes recovered and documented in `DETECTION_ioctl_semantics.md`.

| IOCTL | Function | Method |
|---|---|---|
| `0x22E007` | `0x801` | `METHOD_NEITHER` |
| `0x22E00F` | `0x803` | `METHOD_NEITHER` |
| `0x22E017` | `0x805` | `METHOD_NEITHER` |
| `0x22E01B` | `0x806` | `METHOD_NEITHER` |
| `0x22E01F` | `0x807` | `METHOD_NEITHER` |
| `0x22E023` | `0x808` | `METHOD_NEITHER` |
| `0x22E043` | `0x810` | `METHOD_NEITHER` |
| `0x22E047` | `0x811` | `METHOD_NEITHER` |
| `0x22E04B` | `0x812` | `METHOD_NEITHER` |
| `0x22E04F` | `0x813` | `METHOD_NEITHER` |
| `0x22E053` | `0x814` | `METHOD_NEITHER` |
| `0x22E05B` | `0x816` | `METHOD_NEITHER` |
| `0x22E063` | `0x818` | `METHOD_NEITHER` |
| `0x22E067` | `0x819` | `METHOD_NEITHER` |
| `0x22E06B` | `0x81A` | `METHOD_NEITHER` |

- DeviceType: `0x22` (`FILE_DEVICE_UNKNOWN`)
- Access: `FILE_READ_ACCESS | FILE_WRITE_ACCESS`
- Handler VAs and per-IOCTL semantics: `DETECTION_ioctl_semantics.md` and `DRIVER_IOCTL_HANDLER_STRUCTS.md`.

### 10.4 Kernel notify callbacks (verified)

Recovered from `PspCreateProcessNotifyRoutine`, `PspLoadImageNotifyRoutine`, and `PspCreateThreadNotifyRoutine` arrays in the LiveKD dump.

| Callback type | EAC function offset |
|---|---|
| Process creation/termination | `+0x136B3D` |
| Image load (DLL/driver mapping) | `+0x13790A` |
| Thread creation/termination | `+0x137315` |

**Implication:**
- EAC is notified of every process start/exit, thread start/exit, and image load system-wide.
- This is how it detects blacklisted processes, injected DLLs, and newly loaded drivers.

### 10.5 Minifilter filtering logic (documented)

- Entry stub: `EasyAntiCheat_EOS+0x24809A` → `jmp 0x1403F55B7` (VMP exec blob).
- Full dispatcher carve: `DRIVER_FLT_PREOP_DISPATCHER.md`.
- Deny-path / filtering behavior: `DRIVER_FLT_DENY_PATH_PROBE.md`.
- Current native proof: `FLT_CONTROLLED_PREOP_BASELINE.md` documents two helper-gated
  `STATUS_ACCESS_DENIED` writes and a `FLT_PREOP_COMPLETE` path, verified by
  `extract/probe_flt_native_deny.py` (30/30 checks). A second probe (29/29) closes
  the static chain from protected name callback 1 through outer `0x1400AC77B` and
  helper `0x1400AD108` to that deny predicate. Live activation remains unresolved.
- Current fallback: `NAME_POLICY_OUTER_CURRENT.md` proves the encoded
  `\\Microsoft\\Windows\\Start Menu\\Programs\\Startup` parent-path rule, mutation/name
  gates, and matcher `0x1400AB945`; `extract/probe_startup_fallback.py` passes 36/36.
- Extension hashing: current native update/final `0x14001A9D4`/`0x14001ABE8`
  match SHA1(UTF-16LE) for all 41 records. Mixed-case checks prove ASCII folds to
  lowercase; `é`/`€` remain exact (`extract/probe_name_policy_sha1.py`, 48/48 PASS).
- FLT registration callback details: `DRIVER_FLTREGFILTER_CALLBACKS.md`.

**Note:** The dispatcher is VMProtect-virtualized. The native deny surface is proven,
but complete input-dependent logic and live verdicts require further state recovery.

---

## 11. Tool Development Guide

### 11.1 Reading EAC state

- **Minifilter instances:** `fltmc instances`
- **Driver object:** LiveKD + `!drvobj`
- **FLT_REGISTRATION:** LiveKD + `!fltkd.filter`
- **Process tree:** ETW `Microsoft-Windows-Kernel-Process`
- **File/registry activity:** ProcMon with process filters
- **Network endpoints:** netsh + `etl2pcapng` + `tshark`

### 11.2 Automation scripts

| Script | Purpose |
|---|---|
| `runbook/00-preflight-check.ps1` | Verify tools and environment |
| `runbook/05b-start-focused-etw-trace.ps1` | Start focused WPR trace |
| `runbook/07-stop-traces.ps1` | Stop traces |
| `runbook/10-parse-etl-targeted.ps1` | Parse ETW with xperf |
| `runbook/12-capture-procmon.ps1` | ProcMon capture |
| `runbook/13-livekd-fltkd.ps1` | LiveKD dump + minifilter analysis |
| `runbook/14-extract-driver-objects.ps1` | Driver object extraction |
| `runbook/15-extract-device-dispatch.ps1` | Dispatch table extraction |

### 11.3 Extraction scripts

| Script | Purpose |
|---|---|
| `extract/parse_pcapng_endpoints.py` | Network endpoint extraction |
| `extract/extract_tls_sni.py` | TLS SNI extraction |
| `extract/filter_procmon.py` | ProcMon CSV filtering |
| `extract/extract_hwid_keys.py` | HWID registry key extraction |
| `extract/decode_telemetry.py` | Decrypt and decode telemetry |
| `extract/extract_key_telemetry.py` | Extract specific telemetry events |
| `extract/find_flt_register.py` | Static FLT_REGISTRATION search (fails on packed driver) |

### 11.4 Building around EAC

- **IOCTL research:** Disassemble `EasyAntiCheat_EOS+0x1D4985` to recover IOCTL codes and buffer formats.
- **Minifilter bypass:** PreOperation callbacks at `+0x24809A` and `+0x2480E4` are the interception points.
- **HWID spoofing:** Must target PnP `Enum` properties, not just MachineGuid/SMBIOS.
- **Telemetry analysis:** Use `SSLKEYLOGFILE` + `tshark` to inspect backend communication.

---

## 12. Verified Artifacts

| Artifact | Path |
|---|---|
| Research log | `docs/RESEARCH_LOG.md` |
| Runtime findings | `docs/RUNTIME_FINDINGS.md` |
| Focused WPR profile | `runbook/EAC_Focused.wprp` |
| Network endpoints | `traces/EAC_Network_Endpoints.json` |
| TLS SNI list | `traces/EAC_TLS_SNI.txt` |
| ProcMon summary | `traces/EAC_ProcMon_Summary.json` |
| Telemetry events | `traces/EAC_Telemetry_Events.json` |
| Key telemetry | `traces/EAC_Key_Telemetry.json` |
| Minifilter details | `traces/EAC_FLT_FILTER_DETAIL.txt` |
| Driver objects | `traces/EAC_DRIVER_OBJECTS.txt` |
| Device dispatch | `traces/EAC_DEVICE_DISPATCH.txt` |
| Live kernel dump | `traces/EAC_LiveDump.dmp` |

---

## 13. Remaining Work

- [ ] Resolve 13/15 IOCTL handler semantics (only 2 byte-confirmed) — requires devirt or dynamic trace.
- [ ] Identify PE parsed by `0x22E047` section-header walker — requires dynamic trace.
- [x] ~~Custom `0xFF` minifilter major function~~ → **Solved**: decoy/no-op entry, see `DRIVER_FLT_0xFF_MAJOR_DEVIRT.md`.

---

## 14. References

- [Microsoft WPR custom profiles](https://learn.microsoft.com/en-us/windows-hardware/test/wpt/recording-with-custom-profiles)
- [Microsoft etl2pcapng](https://github.com/microsoft/etl2pcapng)
- [Sysinternals LiveKD](https://learn.microsoft.com/en-us/sysinternals/downloads/livekd)
- [Sysinternals ProcMon](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon)
- [UnknownCheats EAC ProcMon analysis](https://www.unknowncheats.me/forum/rob-run/785321-rob-run-eac-read-written-launch-ban-procmon-analysis.html)


---

## 15. Current Name-Policy Protected Callback Recovery

The current 41-record extension table and all four protected delegates are
recovered in `NAME_POLICY_PROTECTED_CALLBACKS.md`. The older public delegate RVAs
do not apply to this build; current targets are reacquired and byte-verified.

With native helpers executed, 56/56 controlled cases establish:

- common (`png, zip, jpg, jpeg, mp4, avi, gz`), `db`, and `txt` return `1` iff the
  word at `arg0+2` has bit `0x8`; otherwise they return `2`.
- The empty-extension delegate returns `2` for every tested input.
- The dword at `arg3+0x10` is incremented but does not affect the return value.
- Changing mapped access between `0` and `0x10116` does not change these returns.

The known outer contract is `1 = deny`, `2 = no-deny`; the current outer consumer
was not independently re-lifted in this probe. Reproduce with
`python extract/probe_name_callbacks.py`.
