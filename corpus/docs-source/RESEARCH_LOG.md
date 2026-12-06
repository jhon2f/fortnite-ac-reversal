# EAC Research & Execution Log

Master document tracking all research, attempts, failures, and verified findings.
Updated continuously as work progresses.

---

## 1. Goals

- Statically devirtualize EAC user-mode module (DONE — 13,774/13,774 chains).
- Capture live EAC runtime behavior: process tree, file access, registry, network, driver/minifilter.
- Document EAC detection vectors (WinPmem, renamed drivers, HWID ban response).
- Produce a complete EAC dossier.

---

## 2. Environment

| Item | Value |
|---|---|
| OS | Windows 11 |
| Game | Fortnite (EAC_EOS build) |
| EAC service | `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe` |
| EAC driver | `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys` |
| Game EAC dir | `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\` |
| User EAC data | `C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\` |
| Analysis dir | `C:\Users\user\Downloads\eac` |
| Local IP | `[REDACTED]` |

---

## 3. Completed Work

### 3.1 Static analysis
- Full devirt of EAC module: 13,774 chains completed.
- Coverage, xref, cluster, cpu_fault, byte_verify docs regenerated.

### 3.2 Live capture #1 (network + system ETW)
- Started WPR GeneralProfile + netsh trace.
- Played Fortnite, received HWID kick.
- System ETW grew to ~30 GB; deleted to free C: drive.
- Network trace survived: `traces/EAC_Network_Trace.etl` (1.0 GB).

### 3.3 Live capture #2 (runtime ETW)
- WPR GeneralProfile for ~3 minutes: `traces/EAC_Runtime_Trace.etl` (3.6 GB).
- Parsed with xperf actions: process, registry, diskio, filename, services, minifilterdelay.
- Results: process and filename data captured; registry and minifilter empty.

---

## 4. Tools Used

| Tool | Purpose | Status |
|---|---|---|
| `wpr` | ETW capture | Built-in profile works; custom profile fails |
| `netsh trace` | Packet capture | Works; conversion to `.cap` is TXT only |
| `etl2pcapng.exe` v1.11.0 | ETL → pcapng | **Verified: 1 GB → 984 MB in ~2 s** |
| `xperf` | ETW parsing | Works after quoting fix |
| `scapy` | pcapng endpoint extraction | Works; 798k packets in ~3.5 min |
| `pe-sieve64` / `hollows_hunter64` | Process dump | No anomalies found in EAC service |
| `notmyfaultc64` | Crash dump config | Full dump enabled; requires reboot for pagefile |

---

## 5. Issues Encountered & Research

### 5.1 Custom WPR profile fails: `0x80070057` (parameter incorrect)

**Symptom:**
```
wpr -start EAC_Focused.wprp!EACFocused -filemode
The parameter is incorrect. Error code: 0x80070057
```

**Research:**
- WPR custom profiles require correct XML schema and provider declarations.
- `EventProvider` with `ProcessFilter` for kernel providers may not be supported on all builds.
- `SystemProvider` is the correct element for kernel logger flags (ProcessThread, FileIO, Registry, etc.).
- `ProcessFilter` support was added in Windows 10 1709, but behavior varies by provider type.
- Missing or invalid `Keyword` values can also cause `0x80070057`.

**Root cause found:**
- WPR `EventProvider` uses the **`ProcessExeFilter` attribute**, not a `<ProcessFilter>` child element.
- `SystemProvider` does **not** support process filtering at all.
- Provider definition order matters: Collectors → SystemProvider → EventProvider(s).

**Correct syntax:**
```xml
<EventProvider Id="..." Name="Microsoft-Windows-Kernel-Process"
               ProcessExeFilter="FortniteClient-Win64-Shipping.exe;EasyAntiCheat_EOS.exe"/>
```

**Fix applied:**
- `runbook/EAC_Focused.wprp` rewritten to use `ProcessExeFilter` attributes on `EventProvider` entries.
- No `Keywords` specified → defaults to all events for each provider.

**Second error found:** `0xc5586005` — Profile Id must follow `Name.DetailLevel.LoggingMode` convention.
- Wrong: `Id="EAC.Verbose.File"` with `Name="EACFocused"`
- Correct: `Id="EACFocused.Verbose.File"`

**Third error found:** `0xc5580612` — "An Event session cannot be started without any providers."
- Cause: `ProcessExeFilter` with semicolon-separated process names is not supported; WPR drops the providers.
- Workaround: removed all `ProcessExeFilter` attributes. Profile now captures only EAC-relevant providers system-wide (much smaller than GeneralProfile).
- Filter by process name during post-processing instead.

**Fourth issue found:** Manifest-based `EventProvider` entries produce events that `xperf -a` actions do not recognize. `xperf -a registry`, `-a filename`, etc. expect **NT Kernel Logger** events from `SystemProvider`.

**Final working approach:**
- Use `SystemCollector` + `SystemProvider` with keywords: `ProcessThread`, `Loader`, `FileIO`, `FileIOInit`, `DiskIO`, `Registry`, `NetworkTrace`.
- No `Stacks` section (registry stack names caused `0xc5581008`).
- No process filtering (SystemProvider does not support it); filter in post-processing.
- Produces xperf-compatible output.

**Verified result:**
- 338 MB focused ETL vs 3.6 GB GeneralProfile for similar capture window.
- `EAC_REGISTRY_SUMMARY.txt`: 37 KB of registry operation counts.
- `EAC_FILENAMES.txt`: 14 MB of file activity.
- `EAC_PROCESS_SUMMARY.txt`: 50 KB with full Fortnite/EAC process tree.
- `EAC_MINIFILTER_DELAY.txt`: still empty — minifilter events need a different provider or ProcMon.

### 5.2 GeneralProfile did not capture registry or minifilter data

**Symptom:**
- `EAC_REGISTRY_SUMMARY.txt`: "There is no registry data in the trace"
- `EAC_MINIFILTER_DELAY.txt`: "There is no MiniFilter Delay data in the trace"

**Research:**
- WPR GeneralProfile focuses on CPU, disk I/O, file I/O, process/thread, and some network.
- Registry and minifilter events require explicit keywords/providers.
- xperf action `-a registry` needs `Microsoft-Windows-Kernel-Registry` events.
- xperf action `-a minifilterdelay` needs minifilter ETW events.

**Solution:**
- Use a custom profile with `Registry` and `Minifilter` keywords, or use ProcMon which captures these natively.

### 5.3 `netsh trace start` appeared to hang

**Symptom:**
- PowerShell window sat idle after running `06-start-network-trace.ps1`.

**Research:**
- `netsh trace start` normally returns immediately.
- If a previous trace is still finalizing, `netsh trace stop` (called at script start) can block.
- The script also calls `netsh trace stop` before starting, which may hang on large previous traces.

**Workaround:**
- Open a new PowerShell window; the trace is running even if the console appears idle.
- Verify with `netsh trace show status`.

### 5.4 `netsh trace convert` produces TXT, not pcap

**Symptom:**
- Output file named `.cap` but actually text.

**Research:**
- `netsh trace convert` only supports `CSV|XML|EVTX|TXT|No`.
- It does **not** produce Wireshark-compatible pcap/pcapng.

**Solution:**
- Use Microsoft's `etl2pcapng.exe` from [github.com/microsoft/etl2pcapng](https://github.com/microsoft/etl2pcapng).
- Verified: converts 1 GB ETL to pcapng in ~2 seconds.

### 5.5 PowerShell xperf invocation quoting bug

**Symptom:**
```
Invoke-Expression : Unexpected token '-i' in expression or statement.
```

**Cause:**
- `$xperf` variable contained literal quotes, then `$cmd` added more quotes around arguments.
- `Invoke-Expression` parsed the result incorrectly.

**Fix:**
- Use call operator `&` with separate arguments:
  ```powershell
  & $xperf -i $EtwEtl -tle -tti -a $action -ao $out
  ```

### 5.6 EAC launch error: "Please unload QyqlMfzFuANpZHyRak"

**Research:**
- `QyqlMfzFuANpZHyRak` is a randomized/renamed driver or service name.
- EAC maintains a blocklist of known cheat/debug/forensic drivers.
- Randomized names are used by some tools to evade static blocklists; EAC flags them heuristically.

**Resolution:**
- After reboot, the driver was no longer loaded and Fortnite launched successfully.

### 5.7 EAC launch error: "Please close WinPmem"

**Research:**
- WinPmem is a well-known memory acquisition driver used by MemProcFS, Rekall, etc.
- EAC explicitly detects and blocks WinPmem.
- MemProcFS loads `winpmem_x64.sys` as service `pmem`.

**Resolution:**
- Stop/unload the driver: `sc.exe stop pmem` / `sc.exe delete pmem`.
- Reboot if driver cannot be unloaded cleanly.

---

## 6. Verified Runtime Findings

### 6.1 Process tree
```
EpicGamesLauncher.exe
  └── FortniteBootstrapper.exe
        └── FortniteLauncher.exe
              └── FortniteClient-Win64-Shipping_EAC_EOS.exe
                    └── FortniteClient-Win64-Shipping.exe
```
- `EasyAntiCheat_EOS.exe` runs as a service under `services.exe`.

### 6.2 EAC CDN
- URL: `https://modules-cdn.eac-prod.on.epicgames.com/modules/prod-fn/62a9473a2dca46b29ccf17577fcf42d7/win64`
- Response 304 (not modified) on this run.

### 6.3 Key network endpoints
| Proto | Endpoint | Owner | Notes |
|---|---|---|---|
| UDP | `74.125.247.128:3478` | Google | STUN/TURN |
| TCP | `3.167.37.97:443` | CloudFront | Epic/EAC CDN |
| TCP | `18.67.76.128:443` | CloudFront | Epic/EAC CDN |
| TCP | `23.10.105.193:443` | Akamai | Epic CDN |
| TCP | `104.18.16.93:443` | Cloudflare | Epic/EAC API |
| UDP | `3.237.168.28:9083` | AWS | Fortnite game server |

### 6.4 TLS SNI hostnames (from pcapng)
Extracted with `extract/extract_tls_sni.py` → `traces/EAC_TLS_SNI.txt`.

**Epic/EAC-relevant SNI:**
| Hostname | Count | Notes |
|---|---|---|
| `datarouter.ol.epicgames.com` | 19 | Epic telemetry ingestion |
| `api.epicgames.dev` | 17 | Epic API |
| `mcp-gc.live.fngw.ol.epicgames.com` | 16 | Matchmaking |
| `links-public-service-live.ol.epicgames.com` | 11 | Account linking |
| `account-public-service-prod.ol.epicgames.com` | 10 | Auth/account |
| `fn-service-discovery-live-public.ogs.live.on.epicgames.com` | 9 | Service discovery |
| `gc.svc.live.fngw.ol.epicgames.com` | 8 | Game coordinator |
| `social-ban-public-service-prod.ol.epicgames.com` | 3 | **Social/HWID ban checks** |
| `party-service-prod.ol.epicgames.com` | 3 | Party/lobby |
| `global-profile-service.game-social.epicgames.com` | 3 | Player profile |

### 6.5 ProcMon runtime capture (2026-12-05)

**Capture:** `traces/EAC_ProcMon.pml` (1.4 GB) → `traces/EAC_ProcMon.csv` (594 MB) → filtered to 504,218 EAC/Fortnite events.

**Process event counts:**
| Process | Events |
|---|---|
| `FortniteClient-Win64-Shipping.exe` | 475,700 |
| `FortniteClient-Win64-Shipping_EAC_EOS.exe` | 13,187 |
| `EasyAntiCheat_EOS.exe` | 7,492 |
| `FortniteLauncher.exe` | 6,208 |
| `FortniteBootstrapper.exe` | 1,631 |

**EAC service (`EasyAntiCheat_EOS.exe`) activity:**
- Reads `EasyAntiCheat_EOS.sys` (484 events).
- Validates code signing via `SystemCertificates` and `Cryptography\OID` registry keys.
- Writes `service.log`.
- Invokes `powershell.exe` (10 events) — system info gathering.

**HWID fingerprinting (verified):**
All from `FortniteClient-Win64-Shipping.exe` (EAC module injected):
- **GPU:** `HKLM\System\CurrentControlSet\Enum\PCI\VEN_10DE&DEV_1F06&SUBSYS_373C1462&REV_A1\...`
- **Chipset:** `HKLM\System\CurrentControlSet\Enum\PCI\VEN_1022&DEV_1483...` (AMD)
- **Monitor:** `HKLM\System\CurrentControlSet\Enum\DISPLAY\ACR0959\...`
- **Audio:** `HKLM\System\CurrentControlSet\Enum\HDAUDIO\FUNC_01&VEN_10EC&DEV_0892...` (Realtek)
- **USB/HID:** `VID_1038` (SteelSeries), `VID_0C45`
- **Device property GUIDs read:**
  - `{b3f8fa53-0004-438e-9003-51a46e139bfc}` = `DEVPKEY_Device_InstanceId`
  - `{d1885396-39d8-4777-bcff-5e3241483416}` = `DEVPKEY_Device_HardwareIds`

**Other notable registry activity:**
- `HKLM\System\CurrentControlSet\Control\Nls\CustomLocale` / `ExtendedLocale` — 2,500+ reads each (anti-VM/locale check).
- `HKLM\System\CurrentControlSet\Control\UnitedVideo\CONTROL\VIDEO\...` — display mode queries.
- `HKLM\SOFTWARE\Microsoft\SystemCertificates\...` — certificate chain validation.

**Notable file activity:**
- `C:\eac_capture\sslkeys.log` — TLS key log file present (SSLKEYLOGFILE configured).
- Fortnite `.ucas`/`.pak` content files.
- `C:\Users\user\AppData\Local\FortniteGame\Saved\Logs\FortniteGame.log`.

**Network endpoints (ProcMon):**
- Fastly: `199.232.213.133`, `199.232.209.133` (HTTPS)
- AWS game server: `ec2-3-237-155-133.compute-1.amazonaws.com:9026` / `:15026`
- CloudFront: `server-13-35-78-13.iad61.r.cloudfront.net`
- Akamai: `a23-218-217-9.deploy.static.akamaitechnologies.com`

### 6.6 Minifilter registration (verified via `fltmc`)

```
Filter Name            Num Instances    Altitude    Frame
EasyAntiCheat_EOSSys        14          327530        0
```

**Instances attached to:**
- `C:`, `D:`, `E:`, `F:`, `G:`
- `\Device\Mup` (network redirector)

**Altitude analysis:**
- `327530` falls in Microsoft's **FSFilter Anti-Virus** range (`320000–329999`).
- EAC sits below `FileInfo` (`40500`) and above most storage filters.
- `PROCMON25` was also loaded at altitude `385200` during capture.

**Supported features flags:** `00000004` (unknown meaning; likely `FLTFL_INSTANCE_SETUP_FLAGS`).

### 6.7 FLT_REGISTRATION callbacks (verified via LiveKD + kd.exe)

**Driver:** `EasyAntiCheat_EOS.sys`
**Filter:** `EasyAntiCheat_EOSSys`
**Driver base (live):** `0xFFFFF80674450000`

| Callback | Address | Offset |
|---|---|---|
| `FilterUnload` | `0xFFFFF80674698068` | `+0x248068` |
| `OldDriverUnload` | `0xFFFFF806746267F5` | `+0x1D67F5` |
| `PreVolumeMount` | `NULL` | — |
| `PostVolumeMount` | `NULL` | — |
| `InstanceSetup` | `NULL` | — |
| `InstanceQueryTeardown` | `NULL` | — |
| `InstanceTeardownStart` | `NULL` | — |
| `InstanceTeardownComplete` | `NULL` | — |

**Operation registration array** (at `0xFFFFE282B9837D60`):

| MajorFunction | PreOperation | PostOperation |
|---|---|---|
| `IRP_MJ_CREATE` (0x00) | `EasyAntiCheat_EOS+0x24809A` | `NULL` |
| `IRP_MJ_SET_INFORMATION` (0x06) | `EasyAntiCheat_EOS+0x24809A` | `NULL` |
| `0xFF` (custom/non-standard) | `EasyAntiCheat_EOS+0x2480E4` | `NULL` |
| `IRP_MJ_OPERATION_END` (0x80) | — | — |

**Interpretation:**
- EAC intercepts file **create/open** and **set-information** (rename/delete/resize) operations.
- The `0xFF` major function is non-standard; likely a custom/private operation code.
- No post-operation or instance setup/teardown callbacks.

**Extraction method:**
- `livekd64.exe -ml -o EAC_LiveDump.dmp` (no BSOD, no debug mode).
- `kd.exe -z EAC_LiveDump.dmp -c "!fltkd.filter <addr>"` for filter callbacks.
- `db <Operations> L400` for operation array.

---

### 6.8 Decrypted TLS telemetry (verified)

**Method:** `tshark -r EAC_Network_Trace.pcapng -o tls.keylog_file:C:\eac_capture\sslkeys.log`
- `sslkeys.log` (77 MB) contained valid TLS session keys for the capture window.
- Decrypted `datarouter.ol.epicgames.com` POST bodies (JSON).

**Key telemetry events extracted:**
- `Core.PlayerKicked` → `KickReason: PartyKickPlayerCheating`
- `Core.Disconnect` → `Reason: Kicked`
- `Combat.ClientPlayerDeath` during warmup (kick occurred before match start)
- `Matchmaking.ReadyUpBlocked` → `RequiresPreDownload`

**Hardware telemetry sent to Epic:**
- `Launcher.MachineStats`: CPU (`AMD Ryzen 7 5800X3D`), GPU (`RTX 2060 SUPER`), RAM, OS build, driver versions.
- `Launcher.HardwareInfo`: same hardware identifiers.
- `Launcher.PlatformInfo`: OS version.
- `Core.DriverCacheInformation`: device profile, disk sizes, PSO cache stats.

**Event stream endpoints:**
- `datarouter.ol.epicgames.com/datarouter/api/v1/public/data` — main telemetry ingestion.
- `api.epicgames.dev/telemetry/data/` — EOS SDK events.

**Output files:**
- `traces/EAC_Telemetry_Events.json` — event name counts.
- `traces/EAC_Key_Telemetry.json` — full key event payloads.

### 6.9 Driver object and IOCTL dispatch (verified)

**Driver object:** `\Driver\EasyAntiCheat_EOSSys`
- `DriverStart`: `0xFFFFF80674450000`
- `DriverSize`: `0x2C57000`
- `DriverInit`: `EasyAntiCheat_EOS+0x27C438`
- `DriverUnload`: `FLTMGR!FltpMiniFilterDriverUnload`

**Device object:** `EasyAntiCheat_EOS`
- Type: `0x22` (`FILE_DEVICE_UNKNOWN`)
- Flags: `FILE_DEVICE_SECURE_OPEN`
- No device extension (`DevExt = NULL`)

**MajorFunction dispatch table:**

| IRP | Handler | Notes |
|---|---|---|
| `IRP_MJ_CREATE` (0x00) | `EasyAntiCheat_EOS+0x1D48EE` | Open handle to EAC device |
| `IRP_MJ_CLOSE` (0x02) | `EasyAntiCheat_EOS+0x1D48EE` | Close handle |
| `IRP_MJ_DEVICE_CONTROL` (0x0E) | `EasyAntiCheat_EOS+0x1D4985` | **IOCTL interface** |
| All others | `nt!IopInvalidDeviceRequest` | Not supported |

### 6.10 Kernel notify callbacks (verified)

Recovered from LiveKD dump by walking `PspCreateProcessNotifyRoutine`, `PspLoadImageNotifyRoutine`, and `PspCreateThreadNotifyRoutine` arrays and dereferencing `EX_CALLBACK_ROUTINE_BLOCK` entries.

| Callback | EAC offset |
|---|---|
| Process notify | `+0x136B3D` |
| Image load notify | `+0x13790A` |
| Thread notify | `+0x137315` |

### 6.11 IPC dispatcher (eac_usermode) — verified

- Function: `eac_usermode+0x2902`
- Opens `\\.\EasyAntiCheat_EOS` with `GENERIC_READ|GENERIC_WRITE` + `FILE_SHARE_READ|WRITE`
- Calls `DeviceIoControl` with code **`0x22E043`** (inferred `HWID_READ`)
- Input: record pointer (RCX) + size 0x28 (RDX)
- Confirms the bridge from the 8 user-mode `Nt*VirtualMemory` hooks to the driver.

### 6.12 `0x22E047` PE walker — solved by direct disassembly

**Handler VA:** `0x1400CC729`
**Status:** Not virtualized — native x64 code.

**Behavior:**
1. Reads first word of input buffer and applies a keyed multiply/XOR check against an expected constant.
2. Reads `e_lfanew` at `+0x3C`, applies a second keyed check to the PE signature.
3. Reads `NumberOfSections` at PE+6.
4. Iterates section headers with `0x28` stride (`sizeof IMAGE_SECTION_HEADER`).

**Conclusion:** Parses a PE module after keyed header validation. The input is likely an EAC module image, but the exact module and whether it is encrypted are **not proven** by the native code alone.

**Significance:** This handler is used to validate/parse the encrypted EAC module image in memory.

---

## 7. Current Gaps

- [x] ~~Registry activity during EAC runtime~~ → GeneralProfile lacked providers; fixed WPRP now includes Kernel-Registry.
- [x] ~~Minifilter callbacks / driver altitude~~ → Verified via `fltmc`: altitude 327530, 14 instances.
- [x] ~~Full kernel crash dump with EAC driver loaded~~ → LiveKD dump captured at `traces/EAC_LiveDump.dmp`.
- [x] ~~FLT_REGISTRATION callback extraction~~ → Extracted via LiveKD; see section 6.7.
- [x] ~~Focused WPR profile validated and working~~ → Verified `wpr -start` / `wpr -stop` succeed; 14 MB test ETL.
- [x] ~~TLS SNI / HTTP hostnames from packet capture~~ → Extracted; see `traces/EAC_TLS_SNI.txt`.
- [x] ~~EAC service.log contents~~ → Copied to `traces/service.log`; contains only setup process start entries.

---

## 7a. ProcMon automation research

**Command-line switches verified:**
- `/AcceptEula` — bypass EULA
- `/NoConnect` — do not auto-start capture
- `/BackingFile <path.pml>` — write events to file
- `/LoadConfig <config.pmc>` — load saved filter config
- `/Terminate` — stop running instance

**Correction:** `/MaxFileSize` is **not** a valid ProcMon CLI switch (causes "Invalid argument"). History depth must be set via GUI or registry. Removed from automation script.

**Plan for EAC capture:**
1. Download `Procmon64.exe` from Sysinternals.
2. Create filter config (`.pmc`) including only:
   - `FortniteClient-Win64-Shipping.exe`
   - `FortniteLauncher.exe`
   - `EasyAntiCheat_EOS.exe`
   - `FortniteClient-Win64-Shipping_EAC_EOS.exe`
3. Run: `Procmon64.exe /AcceptEula /NoConnect /BackingFile C:\...\EAC_ProcMon.pml /LoadConfig EAC_Filter.pmc`
4. Launch Fortnite, wait for kick.
5. Stop: `Procmon64.exe /Terminate`
6. Convert PML to CSV/XML for analysis.

**Note:** ProcMon loads its own driver. If EAC is running, it may detect ProcMon. Use on a throwaway account/offline instance or accept the detection risk for documentation purposes.

**Research update — ProcMon + EAC compatibility:**
- A [recent UnknownCheats ProcMon analysis of EAC](https://www.unknowncheats.me/forum/rob-run/785321-rob-run-eac-read-written-launch-ban-procmon-analysis.html) confirms ProcMon can run alongside EAC and capture launch→ban activity.
- EAC does **not** explicitly block ProcMon the way it blocks WinPmem.
- Risk: EAC may still flag the ProcMon driver heuristically on some builds. For documentation purposes this is acceptable.

**Additional findings from that research:**
- EAC drops `eac_usermode_<random>.dll` into `C:\Windows\System32\` and loads it into `lsass.exe`.
- EAC reads PnP Enum registry properties for HWID fingerprinting:
  - `HKLM\System\CurrentControlSet\Enum\<bus>\<device>\<instance>\Properties\{b3f8fa53-...}` (Device_InstanceId)
  - `...\Properties\{d1885396-...}` (Device_HardwareIds)
- Devices queried: CPU (ACPI), GPU/chipset (PCI), USB HIDs, HDAUDIO, monitor EDID via `nvlddmkm\State\DisplayDatabase`.
- EAC install GUID in `%APPDATA%\EasyAntiCheat\<guid>` survives game uninstall.

---

## 8. Next Steps

1. **Run focused Fortnite capture** with the now-working WPRP:
   ```powershell
   cd C:\Users\user\Downloads\eac
   wpr -start "C:\Users\user\Downloads\eac\runbook\EAC_Focused.wprp!EACFocused" -filemode
   # Launch Fortnite, wait for kick, then:
   wpr -stop C:\Users\user\Downloads\eac\traces\EAC_Runtime_Trace_Focused.etl
   .\runbook\10-parse-etl-targeted.ps1
   ```

2. **ProcMon capture** for registry key names + minifilter activity:
   ```powershell
   .\runbook\12-capture-procmon.ps1
   ```
   - Backs to `traces/EAC_ProcMon.pml` (512 MB circular).
   - Converts to `traces/EAC_ProcMon.csv` for filtering.
   - Note: ProcMon loads a driver; EAC may detect it. Accept risk for documentation.

3. **Full kernel dump** with EAC loaded, then extract `FLT_REGISTRATION` callbacks.

4. **Update this document** after each step.

---

## 9. References

- [WPR custom profiles](https://learn.microsoft.com/en-us/windows-hardware/test/wpt/recording-with-custom-profiles)
- [etl2pcapng](https://github.com/microsoft/etl2pcapng)
- [netsh trace convert documentation](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/jj129382(v=ws.11))
- [xperf actions](https://learn.microsoft.com/en-us/windows-hardware/test/wpt/xperf-actions)

---

### 6.13 IOCTL handler virtualization status

Direct disassembly of the 13 unresolved handlers:

| IOCTL | Status | Notes |
|---|---|---|
| `0x22E047` | **NATIVE** | PE section-header walker, XOR-encrypted PE parsing |
| `0x22E007` | VMP | Contains `wrmsr` instruction |
| `0x22E017` | VMP | Mid-function label, shared parent |
| `0x22E01B` | VMP | VM micro-op |
| `0x22E01F` | VMP | Safe-dispatch user callback |
| `0x22E023` | VMP | VM-context micro-handler |
| `0x22E04F` | VMP | — |
| `0x22E053` | VMP | — |
| `0x22E05B` | VMP | — |
| `0x22E063` | VMP | — |
| `0x22E067` | VMP | VM arithmetic, stack canary |
| `0x22E06B` | VMP | — |

**Conclusion:** Only `0x22E047` is native. The other 12 require devirtualization.

---

### 6.14 Input-dependent IOCTL selection

The native `IRP_MJ_DEVICE_CONTROL` dispatcher at `0x1400877C5` does not pass the IRP directly to the VMENTER as a stable register argument. It hashes the `(DeviceObject, IRP)` pair and uses the hash to decrypt runtime globals, then enters the VM with state carried in the r12 context frame.

**Implication:** replaying a specific IOCTL requires either:
1. The runtime-decrypted driver image plus the exact VM context slot values for that IRP, or
2. A live capture of the VM frame at the dispatcher entry.

Starting the native entry with a synthetic IRP is not sufficient; it diverges because the runtime globals are absent. This is why `extract/devirt_ioctl_live.py` requires `binaries/EasyAntiCheat_EOS_live.bin`.

---

### 6.15 DriverEntry semantic lift

The real DriverEntry VMENTER at `0x14046E812` is now supported by the VMPLift semantic engine.

- Initial capped run: **256/256 operations classified, 0 unknown**.
- Full run with `--max-handlers 10000` reached the cap in a repeated loop between `0x140BFC0CD` and `0x1403C595C`. **Initialization did not complete.**
- Output directory: `extract/vmplift_driver_entry/`.

**Significance:** The VM engine can trace DriverEntry, but the current synthetic input state drives it into a loop. A realistic r12/VM-frame seed or live driver state is still required for a complete initialization trace.

### 6.16 DriverEntry zero-return experiment

Skipping the external native bridge with `RAX=0` did not break the loop. The run still alternated between `0x140BFC0CD` and `0x1403C595C` and reached the 10,000-step cap.

**Conclusion:** the loop is driven by missing VM-frame state, not by the native call's return value. Further DriverEntry progress requires a realistic r12 frame captured from the live driver.


### 6.17 IOCTL continuation-label audit and direct-path retraction

`python extract/audit_ioctl_entries.py` audited the 14 delegated labels from
`extract/public_refs/bishop_appendices_device-control.md` against the pinned
current driver. Result: 11 labels are mid-instruction relative to their PDATA
parent, two (`0x22E023`, `0x22E04B`) have no PDATA parent, and only `0x22E047`
is a normal instruction start. This does not disprove intentional protected
entries, but it invalidates treating them as fresh VMENTER sites with unrelated
state.

Corrections: `0x22E00F` is RVA `0xCA4A3`, not `0xC74A3`; `0x22E017+1` remains
mid-instruction. `IOCTL_HANDLER_PATHS.md` and all `extract/vmplift_handler_*/`
zero-unknown semantic claims are quarantined. Full evidence and per-label
covering instructions are in `IOCTL_ENTRY_ALIGNMENT_AUDIT.md` and
`extract/ioctl_entry_alignment_audit.json`.

Live extraction remains pending: the prepared script requires elevation and the
current shell receives Win32 access denied opening `traces/EAC_LiveDump.dmp`.
The regression harness still passes 23/23.


### 6.18 DriverEntry self-loop controller recovered

A Triton/Z3 pass over the 2,075-instruction handler at `0x140BFC0CD` reproduced
its exact self-loop target under the captured synthetic context. The controlling
slot is `r12+0x1B0`; its final pre-loop producer is `0x141646A3D` in handler
`0x141644A01`. Zero/one selects native-call bridge `0x140492618` instead of the
loop. The dispatcher base `0x140003DC3` is statically proven correct from the
VMENTER helper, and valid DriverObject/RegistryPath arguments do not alter the
trap. See `DRIVERENTRY_LOOP_STATE.md`; reproduce with
`python extract/analyze_driverentry_loop.py`. Full regression remains 23/23.


### 6.19 DriverEntry full-state replay and low-value retraction

Instrumented VMPLift now captures complete 0x1C0-byte VM context plus all 16
GPRs at producer and loop entry. `extract/replay_driverentry_states.py` reproduces
both baseline outputs exactly. Differential replay shows producer `+0x198`
changes dispatch without changing `+0x1B0`; this is a second path-control input.
Low `+0x1B0` values fault at `0x140BFC3A5`, so the earlier Triton-only prediction
of a clean zero/one escape is retracted. See `DRIVERENTRY_STATE_REPLAY.md`.
The producer Triton AST also failed concrete validation and is excluded.


### 6.20 DriverEntry handler-230 dispatch proof

Per-handler frame snapshots identify `0x141B3533F` as the handler that produces
pre-loop `+0x198 = 0xD7A2BD917B619159`; the writer is `0x141B36B2B`. Full-state
replay validates its next target `0x14040FECD`. A direct-input sweep shows the
rolling key `+0x00` is the only tested input that changes output and dispatch
without faulting. Forcing every skipped native bridge to return one changes the
path but reaches a different stable loop, so all-one returns are ruled out. The
zero-return baseline was rebuilt and confirmed. See `DRIVERENTRY_STATE_REPLAY.md`.


### 6.21 DriverEntry native bridge inventory

Seven native bridges resolve to five internal targets. Four are ordinary global
initializers and are now executed in VMPLift; three calls enter the VMP
subprogram at `0x1400CB753 -> 0x1403E64A7` and remain the nested-VM boundary.
Executing the initializers changes subsequent native arguments but leaves the
protected loop unchanged. Exact callsites and behavior are documented in
`DRIVERENTRY_NATIVE_BRIDGES.md`. Replay passes and the full harness remains 23/23.


### 6.22 Nested-VM call/return closed

Persistent call-depth tracking now executes all three `0x1400CB753` nested-VMP
calls. Each follows the same protected path, exits at `0x14043AFD9` with RAX=0,
and resumes the original outer chain. The DriverEntry loop remains unchanged,
ruling out nested-bridge omission as its cause. Path and evidence are in
`DRIVERENTRY_NESTED_VM.md`; this is control-flow closure, not full C-level
recovery of the nested arithmetic.


### 6.23 Nested-VM global side effects

Nested-only write tracing shows first-call initialization of flags
`0x14032BD90/91` and constant qword `0x14032BD88 = 0x3CD3912D58AB3D5C`, plus a
per-call saved-frame pointer at `0x140377D18`. Later calls skip the initialized
flags. Guarded pseudocode and static predicate evidence are in
`DRIVERENTRY_NESTED_VM.md`. Next identify consumers to name the record.


### 6.24 Nested global consumers

Static and dynamic watchpoints find only helper-internal reads of the nested
flags/constant before the outer stable loop. `0x140377D18` also has two direct
stack-anchor writers at `0x1401043DD` and `0x140385199`. No external consumer is
proven. Details and the bounded negative are in `DRIVERENTRY_NESTED_VM.md`.


### 6.25 Signature DB function-level attribution

Added `DRIVER_SIGNATURE_SYMBOL_MAP.md` and `extract/map_signature_symbols.py`.
Nine distinctive hits resolve to public symbols using the installed kernel's exact
RSDS-matched PDB, with function-fragment validation. Eight other candidates stay
unresolved. Generic anchors and mismatched-section hits are excluded. This maps
code locations, not proven detection predicates or live triggers. Full harness
remains 23/23 PASS.


### 6.26 Signature offset correction and full curated map

The source kernel offsets are file offsets, not RVAs. The previous nine-name map
is superseded. The mapper now converts every offset with PE section data and
verifies all pattern/mask bytes before resolving symbols. All 17 curated hits
pass and receive function-consistent symbols, including KdpReport, KdInitSystem,
KeBugCheck2, KiGetInterruptObjectAddress, KeDeregisterBugCheckCallback, and
IoWriteCrashDump. See `DRIVER_SIGNATURE_SYMBOL_MAP.md`. Harness remains 23/23.


### 6.27 Signature hit instruction/global resolution

Added `DRIVER_SIGNATURE_HIT_DISASM.md`: exact instructions for all 17 validated
hits, with direct calls and RIP-relative globals resolved against the matched PDB.
This identifies specific process-rundown, debugger, crash-dump, SMBIOS, PnP, and
bugcheck code/state without asserting live triggers. Reproduce with
`python extract/disassemble_signature_hits.py`. Harness remains 23/23 PASS.


### 6.28 Complete listed-offset signature map

Added `DRIVER_SIGNATURE_ALL_NTOS_HITS.md` and `extract/map_all_signature_symbols.py`.
All 33 explicitly listed ntoskrnl offsets across the 41 rules are covered: 23
distinctive mappings, 1 weak generic anchor, 9 section mismatches, 0 unresolved
symbols. Offsets belonging to other images are excluded, and rules without listed
offsets remain explicit. Full harness remains 23/23 PASS.


### 6.29 Securekernel signature map

Downloaded and identity-verified the installed securekernel's public PDB. All 14
listed offsets are masked-byte verified: 13 distinctive function mappings, 1
section mismatch, 0 unresolved. See `DRIVER_SIGNATURE_SECUREKERNEL_HITS.md`.
Microsoft did not provide matching public hvix64/hvax64 PDBs for these builds;
hypervisor names remain unresolved. Both mappers and the 23/23 harness pass.


### 6.30 Protected name-policy return predicates recovered

Reacquired the current 41-record table and four delegate VMENTERs after rejecting
stale public RVAs. Native helpers now execute, and 56/56 controlled cases prove
common/db/txt return 1 iff `word(arg0+2) & 0x8`; empty returns 2 for every tested
input. `arg3+0x10` increments without affecting the result. See
`NAME_POLICY_PROTECTED_CALLBACKS.md`; reproduce with
`python extract/probe_name_callbacks.py`. Main dossier §15 links the result.
Full harness remains 23/23 PASS.


### 6.31 Name-policy dossier correction and native byte proof

`28_minifilter_extension_table.md` now contains the verified 41-record list instead
of speculative extensions. Current native instructions independently ground the
result set: `0x1400AA3CE` computes 1/2 from masked access, and `0x1400AA482`
returns 1 unconditionally. The outer consumer's final deny branch remains a
separate unrecovered boundary.


### 6.32 Current outer name-policy body

Located `0x1400AC77B..0x1400AD108` and recovered its counters, callback call,
return propagation, and exact keyed result gate. `NAME_POLICY_OUTER_CURRENT.md`
preserves the runtime-helper and gate-outcome boundary instead of claiming that
callback result 1 always triggers the deny helper. Protected callback predicates
remain as independently measured in the preceding probe.


### 6.33 Outer helper identification boundary

The adjacent function `0x1400AD108` did not reproduce expected snapshot-record
writes and remains unconfirmed. The helper pointer at `0x140314EE8` is runtime-keyed
and does not resolve statically for known access inputs. These negative results are
recorded in `NAME_POLICY_OUTER_CURRENT.md`; next requires same-epoch state, not more
RVA guessing.


### 6.34 Native-entry mode and live-global boundary

VMPLift no longer fabricates a VMENTER seed for native entrypoints. A known
callback regression still returns 2. Native outer-body replay reaches the first
resolver at `0x1400AC87A`, whose target depends on runtime global `0x140314ED0`.
No completed outer-body replay or new IOCTL semantics are claimed.


### 6.35 adll real entry and decryptor boundary

Recovered adll's helper-specific dispatcher base/slot and traced the real VMENTER
to native RAX=1. The path writes no plaintext. A 26-candidate sweep found zero
primary-blob writes and no credible separate plaintext allocation. The PE entry
path is now classified as initialization, not a proven decryptor. See
`ADLL_DECRYPTOR_LIFT.md` and `ADLL_VMENTER_SWEEP.md`. Harness remains 23/23 PASS.


### 6.36 adll payload premise weakened

Prior live export probes report no primary `.data` change after load/tested export
sequences. This evidence is now linked in `ADLL_DECRYPTOR_LIFT.md`; the region is
not assumed to be an encrypted payload awaiting a load/export decryptor. A later
natural consumer remains possible and unverified.


### 6.37 Client-visible kick and SDK contract audit

Added `extract/audit_ban_kick.py` and sanitized `extract/ban_kick_audit.json`.
The bounded telemetry corpus contains exactly one `Core.PlayerKicked` with
`PartyKickPlayerCheating`, with no recovered EOS reason, detection ID, duration,
or account/HWID scope. Reverified four pinned EOSSDK wrapper VA/slot pairs and
57 AntiCheat-prefixed exports. Tested historical ClientActionRequired/ban strings
are absent from both pinned and current installed SDKs. Corrected enum provenance
and the NetProtect/action-message conflation in `BAN_PAYLOAD_CARVE.md`,
`37_eos_sdk_touchpoints.md`, `40_backend_verdict_pipeline.md`,
`41_ban_taxonomy.md`, and the main dossier. See
`BAN_KICK_CLIENT_VISIBLE_MAP.md` for observed versus server-side boundaries.


### 6.38 DriverEntry handler 230 exact arithmetic

Added `extract/lift_driverentry_handler230.py` and
`DRIVERENTRY_HANDLER230_FORMULA.md`. Full captured-state Triton execution reduces
the 1,509 instructions before the final jump to two affine operations:
`+0x198 = input0 + 0x8B0035CBF584168C` and
`next = input0 + 0xB35D783BBA638400` modulo 2^64. Independent Unicorn replay
matches both formulas on the baseline and seven mutations. This is the captured
concrete path only; the producer and outer loop remain open. Baseline replay and
the full 23/23 harness pass.


### 6.39 DriverEntry producer exact arithmetic

`DRIVERENTRY_PRODUCER_FORMULA.md` reduces producer `0x141644A01`'s 1,965
pre-dispatch instructions to `+0x1B0 = input0 + 0x29622B1EBC25E053` and
`next = input0 + 0x2F3513C05A33816E` modulo 2^64. Both match Unicorn on 8/8
inputs. Eliminating input proves `+0x1B0 = next + 0xFA2D175E61F25EE5`, so loop
control cannot vary independently while retaining the same successor on this
path. The new full-state formulas do not rehabilitate the invalidated incomplete
ASTs. Handler-230 regression, replay, and full 23/23 harness pass. Next is the
loop handler itself.


### 6.40 DriverEntry loop full-state expressions

Added `extract/lift_driverentry_loop.py` and `DRIVERENTRY_LOOP_FORMULA.md`. Exact
`control_after` and next-target bitvector expressions now reproduce the captured
self-loop. Ten completed Unicorn runs match both outputs; eight low or
threshold-equal mutations fault before dispatch and are explicitly excluded from
exit evidence. The formulas retain comparison/low-byte predicates rather than a
pretended concise C recovery. All three lifters, both documentation generators,
and the full 23/23 harness pass. Further low-value +0x1B0 sweeps are closed;
progress requires different upstream/live state.


### 6.41 Handler 230 stack-selected paths

VMPLift generic capture now records context/GPRs plus the full 2 MiB synthetic
stack. Captured-stack replay corrects a zero-stack producer prediction to the
actual self-loop branch. `DRIVERENTRY_HANDLER230_STACK_PATHS.md` records two exact
paths: the existing exit formula and a loop formula with next-target constant
`0xB35D783BBA659B80`, differing by `0x21780`. Both pass 8/8 Unicorn
differentials. `HandlerReplayer` accepts optional stack bytes; legacy defaults
remain green. All four lifters and the 23/23 harness pass. Next is the stack/local
selector, not more context-only extrapolation.


### 6.42 Handler 230 selector recovered

Binary-search replay isolated path selection to `0x7FFFFA32`, UTF-16 code-unit
index 9 in the synthetic `\\DosDevices\\EasyAntiCheat_EOS` buffer pointed to by
context `+0x88`. Zero selects the producer; seven tested nonzero values loop.
Only that byte matters within its qword. A separate read trace proves
`0x141B354A8: movzx ebx, word ptr [rax+rcx]` reads the selector exactly once.
See `DRIVERENTRY_HANDLER230_STACK_PATHS.md` and the two selector JSON artifacts.
Selector assertions, read trace, and full 23/23 harness pass. Next is symbolic
recovery of the code unit's dispatch contribution, not a detection-rule guess.


### 6.43 Handler 230 full-domain selector proof

`extract/lift_handler230_selector.py` matches ten Unicorn samples with full
uint16 selector expressions. `extract/prove_handler230_selector.py` proves both
zero/nonzero piecewise outputs by UNSAT negated-equivalence checks over all 65,536
inputs: slot `0xD7A2BD917B619159`/`0xA25E9ABDACB3E7BA` and next
`0x14040FECD`/`0x14043164D`. Proof artifact:
`driverentry_handler230_selector_proof.json`. This closes the selector for the
captured synthetic memory state only. Harness 23/23 PASS; move to another path or
real IOCTL state rather than repeating sweeps.


### 6.44 Current producer stack lift

Captured producer internal index 271 with full stack and matched its real VMPLift
branch in Unicorn. `DRIVERENTRY_PRODUCER_STACK_FORMULA.md` records all three exact
outputs: +0x1B0/next retain their affine formulas, while +0x198 becomes constant
`0xE683095232CE7390` instead of the legacy zero-stack value. All three outputs
pass 8/8 captured-stack differentials. Current and legacy producer lifters plus
the full 23/23 harness pass. Next: current outer-loop internal index 273 with
full stack.


### 6.45 Current outer-loop stack lift

`DRIVERENTRY_LOOP_STACK_FORMULA.md` records current internal index 273 with full
stack. Captured-stack replay matches VMPLift, and all three outputs pass ten
completed Unicorn comparisons; eight faults remain excluded. Control/next raw SMT
is byte-identical to the legacy lift, while +0x198 gains an exact expression.
`extract/lift_driverentry_loop_stack.py`, the legacy lifter, replay generation,
and full 23/23 harness pass. No new exit is claimed. Move to another path/handler
or real delegated-entry state rather than repeating the same sweep.


### 6.46 Generic captured lifter and handler 209

Added `extract/lift_captured_handler.py` with replay-derived baselines and explicit
stack-mode handling. It exactly reproduced every current-producer expression.
`DRIVERENTRY_HANDLER209_FORMULA.md` then reduces the preceding transition's 1,171
instructions to constant +0x198 and affine +0x1B0/next formulas, validated 8/8
with captured stack. A QF_BV UNSAT check proves the split +0x1B0 expression is
ordinary addition. Handler 209, generic regression, and full 23/23 harness pass.
Continue backward through other captured handlers; one instance is not exhaustive.


### 6.47 Host-kick static/live boundary

`HOST_KICK_STATIC_SURFACE.md` records the current packed Fortnite hash/layout,
zero plaintext kick/event strings, and bounded EOSSDK `KickReason` reference
negative. Live OpenProcess succeeded, but module enumeration and all 8,964 sampled
memory reads failed with Win32 5; no host mapping was recovered. Fixed
`META2_dump.py` to report the actual module-API error instead of a misleading
missing-module message. Expected-failure regression, py_compile, and full 23/23
harness pass. A readable unpacked capture remains required.


### 6.48 DriverEntry handler 157 exact lift

`DRIVERENTRY_HANDLER157_FORMULA.md` reduces 1,092 instructions to constant
+0x198, `(input0 + 0xDD2471D491230CBD) >> 56` into +0x1B0, and affine next
`input0 + 0xA3F579CDC16607D9`. All outputs pass 8/8 captured-stack Unicorn checks;
QF_BV proves the top-byte expression equivalence. Full 23/23 harness passes.
This is the captured exit transition only; earlier instances take another loop.


### 6.49 Handler 127 root cause and exact lift

A wrong handler-127 next result was traced to the generic lifter sampling RAX while
`0x140726D7D` is `jmp rcx`. Full register traces are identical; missing memory was
not the cause. Capture now includes image, auxiliary pages, EFLAGS, and optional
trace rows; generic lifting supports `--next-reg` and observed-successor checks.
`DRIVERENTRY_HANDLER127_FORMULA.md` records exact constant +0x198, top-byte +0x1B0,
and affine RCX formulas with 8/8 Unicorn matches. Shift equivalence is UNSAT-proven;
RAX regressions for handlers 209/157 and full 23/23 harness pass.


### 6.50 DriverEntry handler 101 exact lift

`DRIVERENTRY_HANDLER101_FORMULA.md` reduces 1,108 instructions to affine +0x198,
zero +0x1B0, and affine next `input0 + 0x52CA7FE735F3979D`. All three outputs pass
8/8 complete-capture Unicorn checks and the baseline next matches VMPLift.
Rerun and full 23/23 harness pass. Scope remains this captured transition only.


### 6.51 DriverEntry handlers 99–100

`DRIVERENTRY_HANDLER99_FORMULA.md` reduces 945 instructions to affine +0x198,
zero +0x1B0, and affine RCX next `input0 + 0x058AE7034E7EB4D1`. All outputs pass
8/8 complete-capture checks with successor enforcement. Handler 100 is a single
unconditional jump to handler 101 and needs no semantic lift. Full 23/23 harness
passes. Scope remains this captured transition only.


### 6.52 DriverEntry handlers 97–98

`DRIVERENTRY_HANDLER97_FORMULA.md` resolves a native ten-instruction dispatcher,
including rolling-key and +0x198 stores and affine next
`input0 + 0xF192FE9DB953AC81`. Static instructions directly prove the sequence;
generic Unicorn checks pass 8/8 with the observed successor. Handler 98 is only a
direct jump to handler 99. Full 23/23 harness passes. Scope remains this captured
transition plus native byte proof.


### 6.53 DriverEntry transition coverage boundary

Added `DRIVERENTRY_TRANSITION_COVERAGE.md` indexing all recovered transitions,
trampolines, final-register controls, and captured-state scope. The backward walk
reached internal 96's nested epilogue `0x14043AFC9`, already covered by
`DRIVERENTRY_NESTED_VM.md`; it must not be treated as a standalone final-jump
handler. The nested backward walk is closed. Documentation-only update; full
23/23 harness passes. Next is another non-nested detection path or real IOCTL state.


### 6.54 TLV dispatcher class recovery corrected

Fixed `driver_tlv_nested_recursion.py` to validate backward opcode candidates instead
of relying on desynchronization-prone linear decoding. Call `0x140004880` now
correctly recovers `mov edx,0x153` at `0x14000487B`; the generated dossier reports
13/13 classes. Corrected dependent folder analysis. The outer class is static;
the inner class remains runtime-bound. Generator, py_compile, and full 23/23
harness pass.


### 6.55 Controlled FLT pre-op baseline

Added WDK-verified layout/ABI probes and structured `VMP_INIT_IMAGE` inputs.
ABI-correct CREATE and SET_INFORMATION both return `FLT_PREOP_SUCCESS_WITH_CALLBACK`
(0), with 8/8 captured-state Unicorn checks each and byte-identical terminal states.
`FLT_CONTROLLED_PREOP_BASELINE.md` records exact results and supersedes the initial
reversed-register probe. No deny or blacklist predicate was recovered. Full 23/23
harness passes. Next requires controlled blacklisted-name input or live FltMgr trace.


### 6.56 Named FLT CREATE differential

Added WDK-verified `FILE_OBJECT.FileName` / `UNICODE_STRING` construction and ran
clean `\\DosDevices\\NUL` versus blacklist-known `\\DosDevices\\WinPmem`. Both return
0 with identical terminal expressions and 8/8 Unicorn checks each. This bounded
negative does not recover deny behavior or rule out hash-based policies. Updated
`FLT_CONTROLLED_PREOP_BASELINE.md`. Generator and full 23/23 harness pass; do not
repeat the same pair as new coverage.


### 6.57 adll post-b pointer graph

Added `ADLL_BSS_POINTER_TABLE.md` and `extract/analyze_adll_bss_table.py`. Seven
captured roots resolve to four `.rdata` tables, three zero `.data` objects, and 16
executable targets. No primary-blob consumer is proven; the preflight-linked
`0x18008F1B6` is not called a decryptor. Linked from `ADLL_DECRYPTOR_LIFT.md`.
Analyzer, py_compile, and full 23/23 harness pass. The 16 targets are replay
candidates only.


### 6.58 adll payload evidence boundary

Added `ADLL_PAYLOAD_EVIDENCE_BOUNDARY.md` and
`extract/audit_adll_payload_boundary.py`. The 22,272,811-byte primary region has
zero on-disk/runtime differences and entropy 7.999993170. This rejects transformation
in that capture, not encryption or later/out-of-place consumption. Corrected the
plaintext overclaim, export-d decoy wording, and stale load-and-dump decrypt claims.
Probe, syntax checks, and full 23/23 harness pass.


### 6.59 adll natural-consumer probe

Added `tools/probe_adll_natural_consumers.py` and
`ADLL_NATURAL_CONSUMER_PROBE.md`. Valid-pointer b returns `0x94D049BB133111EB`;
a/e return 0. Control, a, e, and a→e processes all complete, with no new MZ/PE
region in any mode. Control churn prevents causal attribution from whole-process
diffs. Linked from `ADLL_DECRYPTOR_LIFT.md`. Aggregate checks and full 23/23
harness pass. More specific input/write tracing remains required.


### 6.60 adll export argument matrix

Added `extract/probe_adll_export_inputs.py` and
`extract/adll_export_input_matrix.json`. Both a and e read a 32-bit value at
arg0+0. Controlled values change paths: a(2) faults while e(2) returns 0, with
other differences recorded. The loop-log `0x18005394A` label was only the enclosing
handler; full traces prove the actual exception is `0x180006220: div r11` with
r11=0 for both a(2) and e(0). Added `extract/analyze_adll_exception_trace.py` and
corrected `ADLL_NATURAL_CONSUMER_PROBE.md`. This is a zero-divisor path, not a
detection verdict. Proof, matrix assertions, and full 23/23 harness pass.


### 6.61 adll divisor lift and multi-binary support

`lift_captured_handler.py` now accepts `--binary`, and the replayer maps that image
correctly. Lifting the preceding valid handler to `div r11` proves the divisor is
constant zero on the captured path, with 8/8 Unicorn checks. The terminal handler
could not be captured after context destruction, so the preceding valid capture was
used. Driver handler-101 regression and full 23/23 harness pass. See
`extract/adll_a2_divisor_formula.json` and `ADLL_NATURAL_CONSUMER_PROBE.md`.


### 6.62 adll table deep metadata

Fixed case-sensitive function lookup in `analyze_adll_bss_table.py`, recovering
14/16 labels. Added direct-call/IAT/string metadata to the pointer-table artifact.
Verified cleanup role for `0x18008E986` and preflight/environment role for
`0x18008F1B6`; examined direct calls are internal helpers, not import thunks.
No blob consumer is inferred. Analyzer assertions and full 23/23 harness pass.


### 6.63 adll d-body call boundary

Added `ADLL_D_BODY_CALL_BOUNDARY.md` and a native VEH breakpoint probe for the real
export-d body's first computed `call r9`. The breakpoint fired and captured all
relevant registers, but R9 is outside loaded modules and the host later exited with
code 2816. No clean completion, API target, or natural consumer is claimed. Fixed
the arithmetic resolver's address/formula/binding errors before reaching that
boundary. Probe builds with /W4 /WX; full 23/23 harness passes.


### 6.64 Native 0x22E047 parser execution proof

Recovered the containing native function at `0x1400CC694`, before the previously
documented parser label. It derives a key from RCX/RDX, prezeros address/size
outputs, and calls a runtime-encoded indirect resolver; parser RAX is the
resolver's return, not a direct caller image pointer. R8 plus stack argument 5
form the exact section-name qword; R9 and stack argument 6 are outputs.

Added `extract/probe_ioctl_22e047.py`, executing actual parser bytes on crafted
PE images. Final result 11/11 PASS. With normal-layout key
`0x0C47394295C18059`, encoded section bias/decrement simplify to 0x18/1 and
success returns `0x11195901`. Corrected dependent documentation and the struct
generator; full harness remains 23/23 PASS. Resolver, target module/name,
natural caller, and top-level IOCTL linkage remain unresolved.


### 6.65 0x22E047 offline resolver check

The on-disk global and normal-layout parser key produce resolver target
`0x43C4AED3DFDBE619`, outside the driver. Added the exact negative result to the
probe JSON and walker dossier. Z3 key-schedule inversion timed out with
`unknown` at 30 seconds and is not treated as a proof. Parser 11/11 and full
harness 23/23 PASS.


### 6.66 Top-level IOCTL native bridges

Current instrumentation identifies `0x1403A06D4 -> 0x14014FF6F` and captures its
arguments. Static formulas resolve callees `0x140097D8E` / `0x140150062` and a
wrapped table entry at `0x14032E020`. That entry is zero on disk; the first callee
uses it as a mandatory divisor, so native execution stops with `#DE`. No value was
fabricated. Restored baseline: 27 VIP steps, 26/26 operations; full harness 23/23
PASS. Details in `IOCTL_NATIVE_BRIDGES.md`.


### 6.67 IOCTL native modular cube and terminal state

Reduced native `0x140097D8E` to `(base^3 mod modulus)&0xFFFFFFFF` for the captured
selector. Actual-byte Unicorn comparisons pass 31/31. Six complete wrapper runs
across nonzero moduli prove identical terminal registers, 37/37 total PASS. Applying
the exact state changes the later bridge's R8 but not its non-image target, so the
wrapper cause is closed. See `IOCTL_NATIVE_BRIDGES.md`. Full harness 23/23 PASS.


### 6.68 Second IOCTL native target producer

Traced target `0x8962BFAF5BB97D89` to VM stack `0x7FFFFB58` and writer
`0x140EA4008`, sourced from local `[rbp-0x58]` at `0x140EA38D7`. Context `+0x1A8`
controls the result; direct comparison thresholds and ten baseline/boundary cases
are recorded. Packaged probe passes 11/11 and full harness 23/23 PASS. Faulting
mutations are excluded as valid transitions; no live meaning is inferred.


### 6.69 FLT native body and Thread fixture

Native body `0x140220000` checks Data.Thread. The old zero-Thread fixture returns 1;
adding a valid Thread reaches shared modular-cube wrapper `0x14014FF6F`, then a
non-image second call target. No native verdict is claimed. The exact wrapper state
model now handles generic call forms. Default bridge-skip corrected NUL/WinPmem
runs complete 21 VIP/20 ops with fresh 8/8 terminal checks. Full harness 23/23 PASS.


### 6.70 FLT native deny proof

Two native writes at `0x1402207B4`/`0x140220977` compute `STATUS_ACCESS_DENIED`
when their preceding helper returns 1. The first branch computes and saves
`FLT_PREOP_COMPLETE=4`. WDK-verified constants and offsets; packaged static/arith
probe passes 30/30. No live trigger or blacklist-name predicate is claimed.
Full harness 23/23 PASS.


### 6.71 FLT/name-policy deny linkage

Resolved both FLT deny-helper calls to outer `0x1400AC77B`. The concrete caller key
makes callback 1 pass the gate and return outer 1; helper resolves to `0x1400AD108`.
This joins protected callback output to ACCESS_DENIED/COMPLETE statically.
`extract/probe_flt_name_policy_chain.py` passes 29/29; deny probe 30/30 and full
harness 23/23 PASS. No live activation claim.


### 6.72 Current name-policy record map

Current callback partition is 4 native access, 27 native always-1, and 10 protected
rows. `verify_name_policy_records.py` passes 56/56, mapping counters, deny count,
retained name, snapshot, age, and original access through record +0x8C. Counter
increments are exactly 1 for the recovered key. Callback generator now preserves
these findings and the resolved deny linkage. 56 callback executions, 29/29 chain
checks, and full 23/23 harness PASS.


### 6.73 Current Startup fallback

Recovered the current encoded Startup path, both decode schedules, exact fallback
access/name/ParentDir gates, and parent matcher `0x1400AB945`. Packaged decoder
passes 36/36; full harness 23/23 PASS. Match returns deny 1, nonmatch 2. This is
static deterministic evidence, not a live path event.


### 6.74 Native extension SHA-1 proof

Resolved and executed current update/final helpers for every table preimage. Distinct
derived selectors and the outer character-count shift were required; initial harness
mismatches were corrected rather than accepted. All 41 native/default digests match
hashlib SHA1(UTF-16LE). Full harness 23/23 PASS.


### 6.75 Extension SHA-1 case folding

Native mixed-case tests prove ASCII uppercase folds to lowercase before hashing;
tested `é` and `€` remain exact. The native SHA-1 probe now covers 41 records plus
7 case/non-ASCII inputs, 48/48 PASS. Full harness 23/23 PASS.


### 6.76 Protected callback NameInfo field

Current outer dataflow identifies callback arg0 as NameInfo. Common/db/txt therefore
return 1 iff `NamesParsed&8`, not an unknown flags word. Record/dataflow probe now
passes 61/61, callback executions 56/56, full harness 23/23 PASS.
