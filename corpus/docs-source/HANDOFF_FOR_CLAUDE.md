# EAC / Fortnite Anti-Cheat Research — Handoff for Claude Code

**Date:** 2026-12-05
**Project directory:** `C:\Users\user\Downloads\eac`
**Status:** EAC integration documented. Fortnite game internals not covered.

---

## 1. Project Goal

Document EasyAntiCheat_EOS (Fortnite) architecture, detection vectors, HWID fingerprinting, kernel driver interfaces, network protocol, and telemetry. Build a complete reference for tool development and anti-cheat research.

---

## 2. Current State

**EAC integration is documented.** Full VMP path tracing and semantic devirt work:
- IOCTL dispatcher: 27-step path, **26/26 operations classified**.
- FLT PreOperation: 21-step path, **20/20 operations classified**.
- Custom `0xFF`: 18-step path, **17/17 operations classified**; decoy/no-op classification confirmed.

See `VMP_LIFT_RESULTS.md`, `IOCTL_DISPATCHER_DEVIRT.md`, and `VMP_HANDLER_SEMANTICS.md`.

Full C-level reconstruction and input-dependent IOCTL paths remain.

**Latest EAC update verified:** CDN module last modified Dec 4 2026. Current `.sys` SHA256:
`3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`

---

## 3. Key Documents

| File | Purpose |
|---|---|
| `docs/EAC_COMPLETE_DOSSIER.md` | **Main reference** — architecture, driver, network, telemetry, tool guide |
| `docs/RESEARCH_LOG.md` | Detailed research log with issues, fixes, verified findings |
| `docs/RUNTIME_FINDINGS.md` | Runtime capture summary |
| `DETECTION_ioctl_semantics.md` | 15 IOCTL codes + handler VAs + semantics |
| `DRIVER_IOCTL_HANDLER_STRUCTS.md` | IOCTL input struct carves |
| `DRIVER_FLT_PREOP_DISPATCHER.md` | Minifilter PreOperation dispatcher analysis |
| `DRIVER_FLT_DENY_PATH_PROBE.md` | Minifilter deny-path behavior |
| `DRIVER_FLTREGFILTER_CALLBACKS.md` | FLT registration callbacks |
| `docs/HANDOFF_FOR_CLAUDE.md` | This file |

---

## 4. Verified Findings Summary

### 4.1 Architecture
- Service: `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe`
- Driver: `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys`
- User-mode module: `C:\Windows\System32\eac_usermode_<random>.dll` injected into game and `lsass.exe`
- Bootstrapper: `FortniteClient-Win64-Shipping_EAC_EOS.exe`

### 4.2 Launch chain
```
EpicGamesLauncher.exe → FortniteBootstrapper.exe → FortniteLauncher.exe
  → FortniteClient-Win64-Shipping_EAC_EOS.exe → FortniteClient-Win64-Shipping.exe
```

### 4.3 HWID fingerprinting
Reads PnP registry properties:
- `HKLM\System\CurrentControlSet\Enum\<bus>\<device>\<instance>\Properties\{GUID}\<index>`
- GUIDs: `{b3f8fa53-...}` (InstanceId), `{d1885396-...}` (HardwareIds)
- Devices: GPU, chipset, monitor, audio, USB/HID, CPU
- Also: BIOS, Nls locale (anti-VM), monitor EDID, network interfaces

### 4.4 Kernel driver
- Minifilter: `EasyAntiCheat_EOSSys`, altitude `327530`, 14 instances
- Device: `\Device\EasyAntiCheat_EOS`
- Dispatch: `IRP_MJ_CREATE`/`CLOSE` → `+0x1D48EE`, `IRP_MJ_DEVICE_CONTROL` → `+0x1D4985`
- FLT callbacks: `FilterUnload` `+0x248068`, `OldDriverUnload` `+0x1D67F5`
- PreOperation: `IRP_MJ_CREATE`/`SET_INFORMATION` → `+0x24809A`, custom `0xFF` → `+0x2480E4`
- Notify callbacks: process `+0x136B3D`, image `+0x13790A`, thread `+0x137315`

### 4.5 IOCTLs
15 codes, DeviceType `0x22`, METHOD_NEITHER:
`0x22E007`, `0x22E00F`, `0x22E017`, `0x22E01B`, `0x22E01F`, `0x22E023`, `0x22E043`, `0x22E047`, `0x22E04B`, `0x22E04F`, `0x22E053`, `0x22E05B`, `0x22E063`, `0x22E067`, `0x22E06B`

### 4.6 Network
- EAC CDN: `modules-cdn.eac-prod.on.epicgames.com`
- Telemetry: `datarouter.ol.epicgames.com`, `api.epicgames.dev`
- Ban checks: `social-ban-public-service-prod.ol.epicgames.com`
- Kick telemetry: `Core.PlayerKicked` with `KickReason: PartyKickPlayerCheating`

### 4.7 Detection vectors
- WinPmem explicitly blocked
- Renamed/debug drivers blocked heuristically
- ProcMon works (not blocked)
- LiveKD works (not blocked)

---

## 5. Automation Scripts

| Script | Purpose |
|---|---|
| `runbook/00-preflight-check.ps1` | Environment verification |
| `runbook/05b-start-focused-etw-trace.ps1` | Focused WPR trace |
| `runbook/07-stop-traces.ps1` | Stop traces |
| `runbook/10-parse-etl-targeted.ps1` | Parse ETW with xperf |
| `runbook/12-capture-procmon.ps1` | ProcMon capture |
| `runbook/13-livekd-fltkd.ps1` | LiveKD dump + minifilter analysis |
| `runbook/14-extract-driver-objects.ps1` | Driver object extraction |
| `runbook/15-extract-device-dispatch.ps1` | Dispatch table extraction |
| `runbook/16-extract-notify-callbacks.ps1` | Notify symbol addresses |
| `runbook/17-dump-notify-arrays.ps1` | Notify array dump |
| `runbook/18-deref-notify-blocks.ps1` | Dereference callback blocks |
| `runbook/19-inject-ioctl-logger.ps1` | IOCTL logger injection (blocked by EAC) |

---

## 6. Extraction Scripts

| Script | Purpose |
|---|---|
| `extract/parse_pcapng_endpoints.py` | Network endpoint extraction |
| `extract/extract_tls_sni.py` | TLS SNI extraction |
| `extract/filter_procmon.py` | ProcMon CSV filtering |
| `extract/extract_hwid_keys.py` | HWID registry extraction |
| `extract/decode_telemetry.py` | Telemetry decoding |
| `extract/extract_key_telemetry.py` | Key telemetry events |
| `extract/find_flt_register.py` | Static FLT_REGISTRATION search |
| `extract/disasm_eac_functions.py` | Driver function disassembly |

---

## 7. Artifacts

| Artifact | Path |
|---|---|
| Live kernel dump | `traces/EAC_LiveDump.dmp` |
| Network endpoints | `traces/EAC_Network_Endpoints.json` |
| TLS SNI list | `traces/EAC_TLS_SNI.txt` |
| ProcMon summary | `traces/EAC_ProcMon_Summary.json` |
| Telemetry events | `traces/EAC_Telemetry_Events.json` |
| Key telemetry | `traces/EAC_Key_Telemetry.json` |
| Minifilter details | `traces/EAC_FLT_FILTER_DETAIL.txt` |
| Driver objects | `traces/EAC_DRIVER_OBJECTS.txt` |
| Device dispatch | `traces/EAC_DEVICE_DISPATCH.txt` |
| Notify functions | `traces/EAC_NOTIFY_FUNCTIONS.txt` |
| Latest CDN module | `traces/eac_cdn_module_latest.bin` |

---

## 8. Remaining Work

1. **Custom `0xFF` major function purpose** — requires dynamic analysis or devirtualization.
2. **Full C-level devirtualization** of VMProtect-protected functions — entry points documented, logic not recovered.
3. **Server-side ban logic** — invisible, cannot be documented from client-side analysis.
4. **Exact detection signatures** — which patterns trigger bans.

---

## 9. How to Continue

1. Read `docs/EAC_COMPLETE_DOSSIER.md` first.
2. For IOCTL work, see `DETECTION_ioctl_semantics.md` and `DRIVER_IOCTL_HANDLER_STRUCTS.md`.
3. For minifilter work, see `DRIVER_FLT_PREOP_DISPATCHER.md` and `DRIVER_FLT_DENY_PATH_PROBE.md`.
4. To re-verify current EAC version:
   ```powershell
   Get-FileHash 'C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys' -Algorithm SHA256
   ```
   Expected: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`

---

## 10. Notes for Claude Code

- All offsets are from EAC driver with ImageBase `0x140000000`, file SHA256 above.
- Live driver base was `0xFFFFF80674450000` during analysis.
- The driver is VMProtect-virtualized; static disassembly shows VM glue, not C logic.
- User-mode module is 100% devirtualized (13,774/13,774 chains) in `extract/vmplift_*`.
- Network capture decryption works with `SSLKEYLOGFILE` + `tshark`.
- EAC blocks process injection (`VirtualAllocEx` error 5). Alternative: static analysis or dynamic tracing.
