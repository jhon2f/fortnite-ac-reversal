# Fortnite's EAC Certificates folder + complete error code map

Byte-verified from Fortnite's installed EAC assets.

## Certificates/base.cer — Fortnite's EAC signing certificate

**File**: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\Certificates\base.cer`
**Size**: 1,140 bytes (DER-encoded X.509)

Parsed:
```
Subject:    CN=prod-fn                 ← matches productid in Settings.json
Issuer:     CN=Anti-Cheat Integrity Intermediate CA1,
            OU=Online Services, O=Epic Games, L=Cary,
            ST=North Carolina, C=US
Serial:     0x59fda3f4fa49dc82
Not before: 2023-04-17 12:39:36 UTC
Not after:  2083-04-17 12:39:36 UTC  (60 YEARS validity!)
Signature:  sha256WithRSAEncryption
Public key: RSA-2048
Extensions:
  subjectKeyIdentifier (non-critical)
  keyUsage (critical): digital_signature + key_cert_sign + crl_sign
  basicConstraints (critical): CA=True, pathLength=1

SHA-256 fingerprint: b67db25da454d789c441e397fc82a6d838de0461b05b1ec34667ba1dc7382349
SHA-1   fingerprint: 3bb1d6afc35f2e62bd4b4b5ecc9c8b3b34388ed1
```

### Interpretation

Epic operates an internal PKI called **"Anti-Cheat Integrity"** under
their "Online Services" organizational unit. The hierarchy:

```
Anti-Cheat Integrity Root CA (not in this file; issued the intermediate)
  └── Anti-Cheat Integrity Intermediate CA1
        └── CN=prod-fn (this cert, 2023-2083 validity)
              └── [per-module certs it can issue, pathLength=1→0]
```

**Each EAC-protected game gets its own CN cert** (prod-fn for Fortnite,
prod-xxx for other games). The cert is used to sign anti-cheat modules
downloaded from `https://modules-cdn.eac-prod.on.epicgames.com/modules/
prod-fn/62a9473a2dca46b29ccf17577fcf42d7/{system}`.

The launcher verifies module signatures with this cert chain before
loading them into the game process.

## Certificates/runtime.conf — 1,108 bytes of encrypted/signed config

High-entropy binary blob (256/256 unique bytes). First 16 bytes:
`86 87 49 30 a2 6e a2 34 4f 0f 2b e1 55 17 9e 41`

Doesn't match any standard magic. Likely:
- An encrypted runtime configuration
- Signed by prod-fn's private key
- Loaded by the launcher at startup for per-deployment EAC config
  (which checks to enable/disable, telemetry endpoints, etc.)

**SHA-256**: `23355cbed29a1b5fe44f09786f0ecb94d8e235552c0f5bc7e7c4763113c1d72e`

## COMPLETE ERROR CODE ENUMERATION (byte-verified from en_us.cfg)

### `game_error` — runtime cheat detection

| Key | English string | What it detects |
|-----|----------------|-----------------|
| error_catalogue_corrupted | "Corrupt Easy Anti-Cheat Hash Catalogue" | Tampered/corrupted hash catalogue |
| error_catalogue_not_found | "Easy Anti-Cheat Hash Catalogue not found" | Missing catalogue |
| error_certificate_revoked | "EAC index certificate revoked" | Cert chain revoked |
| error_corrupted_memory | "Corrupted memory" | Memory tamper detection |
| error_corrupted_network | "Corrupted packet flow" | Network packet tampering |
| error_file_forbidden | "Unknown game file" | File not in catalogue |
| error_file_not_found | "Missing required file" | Expected file missing |
| error_file_version | "Unknown file version" | Wrong version of a file |
| error_module_forbidden | "Forbidden module" | Blacklisted DLL loaded |
| error_system_configuration | "Forbidden system configuration" | Bad Windows config |
| error_system_version | "Untrusted system file" | Tampered Windows file |
| error_tool_forbidden | "Forbidden tool" | Cheat tool detected |
| error_violation | "Internal anti-cheat error" | Generic violation |
| error_virtual | "Cannot run under Virtual Machine" | VM detection |
| executable_not_hashed | "Could not locate game executable entry in the catalogue" | Game exe not catalogued |
| error_missing_secure_core_feature | "{0} is required to play" | Missing secure-core feature |
| error_service_unavailable | "Easy Anti-Cheat service is unavailable" | Service down |

### `launcher_error` — startup anti-tamper blocks (Windows)

| Key | Blocks |
|-----|--------|
| error_debugger | Any debugger attached |
| error_kernel_debug | Kernel debugging enabled |
| error_kernel_dse | Driver Signature Enforcement disabled |
| error_kernel_modified | "Forbidden Windows kernel modification detected" |
| error_driver_verifier_enabled | Driver Verifier on |
| error_dotlocal | DotLocal DLL redirection (DLL hijacking vector) |
| error_patched | Patched Windows boot loader |
| error_patched_boot_loader | "Kernel Patch Protection disabled" |
| error_safe_mode | Running under Safe Mode |
| error_bad_exe_format | Wrong bitness (32 vs 64) |
| error_uncpath_forbidden | Game on network share (UNC path) |
| error_forbidden_tool | Named tool open ("Please close {0}") |
| error_forbidden_driver | Named driver loaded ("Please unload {0}") |
| error_unrecognized_blacklisted_driver | Unknown blacklisted driver |
| error_deleted_driver | Driver loaded but file missing (reboot required) |
| error_unsigned_driver | Unsigned driver loaded (reboot required) |
| error_incompatible_driver_version | EAC driver version mismatch |
| error_incompatible_service | EAC service version mismatch |
| error_another_launcher | Another EAC launcher running |
| error_instance_count_limit | Max simultaneous games exceeded |
| error_game_running | Same game already running |

### `launcher_error` — hardware/platform requirements

| Key | Requires |
|-----|----------|
| error_unsupported_hvci | VBS requires TPM+Secure Boot to be enabled |
| error_unsupported_hyperv | Hyper-V requires VBS |
| error_win10_required | Windows 10+ |
| error_winupdate_required | May 2020 Update or newer |
| error_unsupported_arm64 | ARM64 CPU not supported |
| error_arm64_not_supported_for_game | ARM64 not supported per-game |
| error_unsupported_machine_arch | Unknown arch |
| error_memory | Insufficient RAM |
| error_disk_space | Insufficient disk |

### `launcher_error` — Linux / Steam Deck specific

| Key | Requires |
|-----|----------|
| error_active_hide_pid | `/proc` hidepid must be OFF |
| error_case_sensitive_game_path | Game path must be case-insensitive |
| error_dtrace_enabled | DTrace must be OFF |
| error_service_steamruntime | Steam Runtime container needs Flatpak or Steam client |
| error_service_steamos_gamingmode | SteamOS Gaming Mode blocked (needs Desktop Mode for setup) |
| error_service_snap | Steam Snap not allowed |
| error_kernel_lockdown | Linux kernel lockdown must be `integrity` |
| error_tpm2_unavailable | TPM 2.0 required |
| error_iommu_disabled | IOMMU must be enabled |
| error_kexec_enabled | `sysctl.kernel.kexec_load_disabled=1` required |
| error_bpf_lsm_unavailable | BPF LSM must be enabled |
| error_secure_boot_disabled | Secure Boot required |
| error_measured_boot_missing | Measured boot into TPM required |

### `launcher_error` — network / CDN

| Key | Means |
|-----|-------|
| error_connection | CDN connect failed |
| error_dns | DNS resolve failed |
| error_connection_failed | Generic connection fail |
| error_dns_resolve_failed | DNS resolve to proxy failed |
| error_dns_connection_failed | CDN connection failed (Curl code) |
| error_http_response | HTTP error from CDN |

### `launcher_error` — module load

| Key | Means |
|-----|-------|
| error_module_load | Module load failed generic |
| error_module_not_found | No module for this game/platform |
| error_module_loading | Load error during init |
| error_module_initialize | `Module initialization failed with {0}` |
| error_certificate_validation | EAC code signing cert invalid |
| error_configuration | Config validation failed |
| error_service_invalid_signature | Service signature invalid |
| error_service_install_failed | Service install failed |
| error_service_update_timeout | Service update timed out |
| error_service_update_games_running | Other EAC games must exit first |

### `launcher_error` — other

| Key | Means |
|-----|-------|
| error_working_directory_not_found | CWD doesn't exist |
| error_game_binary_not_found | Game exe missing |
| error_game_binary_not_found_wine | Game exe missing (Wine path) |
| error_game_binary_is_directory | Target is a directory |
| error_game_binary_is_dot_app | macOS .app bundle wrong |
| error_create_process | CreateProcess failed |
| error_create_thread | CreateThread failed |
| error_set_environment_variables | SetEnv failed |
| error_failed_path_query | Failed to get process path |
| error_disallowed_cdn_path | Incorrect CDN URL (config tamper?) |
| error_unknown_process | Unrecognized game client |
| error_unknown_game | Unconfigured game (no cert chain) |
| error_game_security_violation | "{0}" generic violation |
| error_driver_handle | Failed to open EAC driver handle |

### `setup_error` — installation blocks

| Key | Means |
|-----|-------|
| error_encrypted | EAC install folder encrypted (BitLocker?) |
| error_not_installed | EAC not installed |
| error_registry | No registry access |
| error_rights | Insufficient privileges |
| error_service | Service create failed |
| error_system | System32 access denied |

## Summary — EAC's complete detection surface

EAC blocks game launches when ANY of these are true:

**Debugger/Tamper detection (Windows)**:
- Debugger attached (user-mode or kernel)
- KPP disabled (patchguard off)
- DSE disabled (driver sig enforcement)
- Driver Verifier on (used for debugging)
- Kernel modification detected
- Boot loader patched
- Unsigned driver loaded
- Blacklisted driver loaded
- VM detected
- Safe Mode

**Platform integrity (Windows)**:
- VBS without TPM+Secure Boot
- Hyper-V without VBS
- Missing secure-core features
- Windows < 10 or missing May 2020 update

**Platform integrity (Linux)**:
- hidepid enabled
- case-sensitive game path
- DTrace enabled
- kernel lockdown ≠ integrity
- TPM 2.0 absent
- IOMMU disabled
- kexec_load_disabled ≠ 1
- BPF LSM absent
- Secure Boot off
- Measured boot missing

**Game integrity**:
- Executable not in hash catalogue
- Hash catalogue corrupted/missing
- Certificate revoked
- Memory tampered
- Packet flow tampered
- Unknown/forbidden file loaded
- Unknown file version
- Forbidden module in process
- Forbidden tool open

**Network/service**:
- CDN unreachable
- Service down/signature invalid
- Backend kill-switch active

## Files analyzed

- `Certificates/base.cer` (1,140 B) — Fortnite's EAC signing cert
- `Certificates/runtime.conf` (1,108 B) — encrypted runtime config
- `Localization/en_us.cfg` (10,942 B) — complete English error strings
- 17 other locale files (same keys, different languages)
- `Licenses/Apache-2.0.txt`, `MIT.txt`, `Licenses.txt` — library licenses
