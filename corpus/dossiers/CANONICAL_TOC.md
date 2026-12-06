# EAC Repository — Canonical Table of Contents

**Last updated:** 2026-12-05

---

## Start Here

| Document | Purpose |
|---|---|
| `docs/EAC_COMPLETE_DOSSIER.md` | **Main consolidated reference** — architecture, driver, network, telemetry, tool guide |
| `docs/HANDOFF_FOR_CLAUDE.md` | Agent handoff with verified findings and file links |
| `AI_STATE.md` | Project brain, pinned binary hashes, current objective |
| `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` | Comprehensive gap analysis (32 gaps + 15 meta-gaps) |

---

## Numbered Documentation Set (00–45)

**Meta:** `00_glossary.md`, `01_reading_order.md`

**Kernel & driver:**
- `10_architecture_overview.md`
- `11_driver_load_and_init.md`
- `12_kernel_callbacks.md`
- `13_handle_stripping.md`
- `14_memory_integrity_scans.md`
- `15_dse_hvci_vbs.md`
- `16_hypervisor_detection.md`
- `17_patchguard_interaction.md`
- `18_timing_and_tsc_checks.md`
- `19_driver_signature_and_cert_chain.md`
- `20_physical_memory_paths.md`
- `21_ioctl_surface.md`
- `22_kernel_module_integrity.md`
- `23_historical_bypass_surface_kernel.md`

**User-mode / network / backend:**
- `30_usermode_module_layout.md`
- `31_usermode_hooks.md`
- `32_process_environment_scans.md`
- `33_input_device_integrity.md`
- `34_overlay_and_window_detection.md`
- `35_dxgi_and_gpu_surface.md`
- `36_launcher_and_easy_services.md`
- `37_eos_sdk_touchpoints.md`
- `38_ue5_antitamper_integration.md`
- `39_telemetry_channel.md`
- `40_backend_verdict_pipeline.md`
- `41_ban_taxonomy.md`
- `42_hwid_fingerprinting.md`
- `43_battleye_coexistence.md`
- `44_historical_bypass_surface_usermode.md`
- `45_references_and_sources.md`

---

## Key Analysis Documents

| Document | Topic |
|---|---|
| `DETECTION_ioctl_semantics.md` | 15 IOCTL codes + handler VAs + semantics |
| `DRIVER_IOCTL_HANDLER_STRUCTS.md` | IOCTL input struct carves |
| `DRIVER_FLT_PREOP_DISPATCHER.md` | Minifilter PreOperation dispatcher |
| `DRIVER_FLT_DENY_PATH_PROBE.md` | Minifilter deny-path behavior |
| `DRIVER_FLTREGFILTER_CALLBACKS.md` | FLT registration callbacks |
| `EAC_USERMODE_STUB_ANALYSIS.md` | eac_usermode stub analysis |
| `SIGNATURE_DB_STRUCTURE.md` | 24-rule signature DB structure |
| `EAC_MASTER_DOSSIER.md` | Master dossier |
| `EAC_FINAL_DOSSIER.md` | Final dossier |
| `MASTER_VERIFICATION_STATUS.md` | Verification status |

---

## Runtime Capture Documents

| Document | Topic |
|---|---|
| `docs/RUNTIME_FINDINGS.md` | Runtime ETW/ProcMon findings |
| `docs/RESEARCH_LOG.md` | Research log with issues and fixes |
| `traces/EAC_Network_Endpoints.json` | Network endpoint extraction |
| `traces/EAC_TLS_SNI.txt` | TLS SNI hostnames |
| `traces/EAC_ProcMon_Summary.json` | ProcMon filtered summary |
| `traces/EAC_Key_Telemetry.json` | Decrypted telemetry events |
| `traces/EAC_FLT_FILTER_DETAIL.txt` | Minifilter filter details |
| `traces/EAC_DRIVER_OBJECTS.txt` | Driver object dump |
| `traces/EAC_DEVICE_DISPATCH.txt` | Device dispatch table |
| `traces/EAC_NOTIFY_FUNCTIONS.txt` | Notify callback functions |

---

## Automation Scripts

**Runbook (`runbook/`):**
- `00-preflight-check.ps1` — environment verification
- `05b-start-focused-etw-trace.ps1` — focused WPR trace
- `07-stop-traces.ps1` — stop traces
- `10-parse-etl-targeted.ps1` — ETW parsing
- `12-capture-procmon.ps1` — ProcMon capture
- `13-livekd-fltkd.ps1` — LiveKD + minifilter analysis
- `14-extract-driver-objects.ps1` — driver object extraction
- `15-extract-device-dispatch.ps1` — dispatch table extraction
- `16-extract-notify-callbacks.ps1` — notify symbol addresses
- `17-dump-notify-arrays.ps1` — notify array dump
- `18-deref-notify-blocks.ps1` — callback block dereference
- `19-inject-ioctl-logger.ps1` — IOCTL logger injection

**Extraction (`extract/`):**
- `parse_pcapng_endpoints.py` — network endpoints
- `extract_tls_sni.py` — TLS SNI
- `filter_procmon.py` — ProcMon filtering
- `extract_hwid_keys.py` — HWID registry keys
- `decode_telemetry.py` — telemetry decoding
- `extract_key_telemetry.py` — key telemetry events
- `find_flt_register.py` — FLT_REGISTRATION search
- `disasm_eac_functions.py` — driver function disassembly
- `disasm_ipc_dispatcher.py` — IPC dispatcher disassembly
- `carve_signature_db.py` — signature DB carve
- `eac_usermode/` — eac_usermode analysis scripts

---

## Pinned Binaries

| Binary | SHA256 |
|---|---|
| `binaries/eac_usermode/eac_usermode_485212454814.dll` | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| `binaries/eossdk/EOSSDK-Win64-Shipping.dll` | `35D960292E1C4D379D744913EF19169ACA3BF479683FB104CFCD270079635B60` |
| `binaries/launcher/FortniteClient-Win64-Shipping_EAC_EOS.exe` | `623C2D5AB02D9B2ADDEA963AE9028BAA39AEAA424248287F700B9BCED48B2E02` |
| `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys` | `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B` |

---

## Gap Tracking

- `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` — master gap report
- `SIGNATURE_DB_STRUCTURE.md` — signature DB structure (G004)
- `docs/RESEARCH_LOG.md` — ongoing research log

**Recently closed gaps:**
- G001: eac_usermode stub preserved
- G003: EOSSDK + launcher pinned
- G010: IPC dispatcher IOCTL identified (`0x22E043`)

**Open high-priority gaps:**
- G002: CDN-module byte equivalence (needs fresh adll dump)
- G004: Signature DB attribution (structure documented, attribution pending)
- G005: 13/15 IOCTL semantics resolution
- G006: PE identification for `0x22E047` walker
- G009: Custom `0xFF` minifilter devirt
