# Section 08: EOSSDK + Fortnite side

This section covers the Fortnite-embedded EOSSDK anti-cheat surface living inside
`EOSSDK-Win64-Shipping.dll` and the `FortniteClient-Win64-Shipping_EAC_EOS.exe`
launcher. The docs extracted cover the Subject/Observer pattern, NotifyManager
(primary and secondary), OnAction callback plumbing, 18 FireNotify trampolines,
AntiCheat server/client vtables, delay-import stubs, and the full enumeration of
`EOS_AntiCheat*` and `EOS_Platform_*` exports.

---

## Binary context (FortniteClient-Win64-Shipping_EAC_EOS.exe)

Two binaries sit at the top of the EOSSDK side of Fortnite's anti-cheat stack:

| Binary | Path | Size | Role |
|---|---|---|---|
| `FortniteClient-Win64-Shipping_EAC_EOS.exe` | `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\...` | 5,210,040 B (5.2 MB) | Launcher / Bootstrapper |
| `EOSSDK-Win64-Shipping.dll` | same folder | 47,839,632 B (~45.6 MB) | EOS SDK with all `EOS_AntiCheat*` entry points |
| `FortniteClient-Win64-Shipping.exe` | same folder | 508 MB | Real game exe (packed; TLS cb `0x15e4f4800` unpacks) |

PE basics for `FortniteClient-Win64-Shipping_EAC_EOS.exe`:

- Machine: x86-64 (0x8664)
- ImageBase: `0x140000000`
- EntryPoint: `0x1402a37c0`
- SizeOfImage: `0x502000`
- Imports: **411** across **15** DLLs (KERNEL32=177, USER32=112, WS2_32=25, GDI32=23, WINMM=21, CRYPT32=16, ADVAPI32=13, IMM32=9, SETUPAPI=6, SHELL32=7, ole32=5, VERSION=3, bcrypt=1, OLEAUT32=1)
- Statically-linked crypto: **OpenSSL** (`sha256WithRSAEncryption`, `dhSinglePass-cofactorDH-sha256kdf-scheme`, `pkey_siphash_init`, `CMS_digest_verify`, `cms_Receipt_verify`)
- Embeds `DigiCert Trusted Root G4` in `.rdata` as Linux cert-store fallback
- User-Agent: `Easy Anti-Cheat EOS Bootstrapper/2.0.0`
- Single-instance semaphore: `EasyAntiCheatLauncherSemaphore`
- Wine/Linux explicit support: `wine_get_host_version`, `wine_get_version`, `/tmp/eac_wine_pid_%X`, "Running under Wine on MacOS"

Section layout of the launcher:

| Section | VA | VSize | Role |
|---|---|---|---|
| `.text` | 0x140001000 | 0x2e3d96 (2.97 MB) | code |
| `.rdata` | 0x1402e5000 | 0x1b7ef4 (1.72 MB) | ro-data |
| `.data` | 0x14049d000 | 0x11bd8 (71 KB) | rw-data |
| `.pdata` | 0x1404af000 | 0x26124 (152 KB) | exception unwind |
| `.fptable` | 0x1404d6000 | 0x100 | fn-ptr table |
| `.tls` | 0x1404d7000 | 9 | TLS |
| `_RDATA` | 0x1404d8000 | 0x1f4 | extra ro |
| `.rsrc` | 0x1404d9000 | 0x21d58 (135 KB) | resources |
| `.reloc` | 0x1404fb000 | 0x6e64 (28 KB) | relocations |

`EOSSDK-Win64-Shipping.dll` section layout (ImageBase `0x180000000`):

| Section | VSize | Role |
|---|---|---|
| `.text` | 0x1a74901 (27 MB) | code |
| `malloc_h` | 0x7d9 | heap metadata |
| `.rodata` | 0x8c0 | ro-data |
| `.rdata` | 0x11e9932 (18 MB) | imports, strings, vtables |
| `.data` | 0x11b788 (1.1 MB) | rw-data |
| `.pdata` | 0xec5ec | exception unwind |
| **`.eos`** | **0xa4 (164 B)** | **Custom EOS SDK metadata section** |
| `_RDATA` | 0x2308 | extra ro |
| `.rsrc` | 0x68a8 | resources |
| `.reloc` | 0x1bec4 | relocations |

- Static libs linked: MSVCP140, VCRUNTIME140, CRYPT32, WINTRUST, WS2_32, WINHTTP, KERNEL32, USER32, ADVAPI32
- Imports: **505** fns across **29** DLLs
- Exports: **1,086 total**, of which **57** are `EOS_AntiCheat*`

---

## Fortnite EAC launcher initial analysis

Fortnite's anti-cheat flow:

```
Player launches Fortnite
  -> FortniteBootstrapper.exe
  -> FortniteClient-Win64-Shipping_EAC_EOS.exe (launcher)
    -> downloads modules from CDN (CMS-signed, verified via statically linked OpenSSL)
    -> acquires EasyAntiCheatLauncherSemaphore
    -> calls into EAC runtime
    -> launches FortniteClient-Win64-Shipping.exe (real game, 508 MB)
```

Byte-verified configuration from `EasyAntiCheat/DefaultSettings.json`:

```json
{
  "title"              : "Fortnite",
  "executable"         : "FortniteClient-Win64-Shipping.exe",
  "productid"          : "prod-fn",
  "sandboxid"          : "fn",
  "deploymentid"       : "62a9473a2dca46b29ccf17577fcf42d7",
  "requested_splash"   : "EasyAntiCheat/SplashScreen.png",
  "wait_for_game_process_exit": "true",
  "hide_bootstrapper"  : "false",
  "hide_gui"           : "false",
  "allow_null_client"  : "false"
}
```

EAC module CDN endpoints (from launcher string tables):

- Production: `https://modules-cdn.eac-prod.on.epicgames.com/modules/{{productid}}/{{deploymentid}}/{{system}}`
- Development: `https://modules-cdn.eac-gamedev.on.epicgames.com/modules/{{productid}}/{{deploymentid}}/{{system}}`

Fortnite's prod URL resolves to:

```
https://modules-cdn.eac-prod.on.epicgames.com/modules/prod-fn/62a9473a2dca46b29ccf17577fcf42d7/windows_x64
```

System tags observed: `windows_x64`, `linux_x64_x86`, `linux_x86_x64`.

Mangled C++ launcher namespaces (from RTTI):

```cpp
namespace easyanticheat::launcher {
  class AntiCheatLauncher {
    void InitializeAntiCheat(const vector<uint8_t>&);
    void Start(...);
    EAC_ModuleDownloadProgressResult OnModuleDownloadProgress(uint, uint);
    EAC_PromptResponse OnModulePrompt(...);
    EAC_PromptResponse OnGameLaunch(...);
    void BeginExitPolling();
    void HandleProtectedGameLaunchResult(EAC_ProtectedGameLaunchResult, const char*);
  };
}
class cWinLoader {
  void InitializeAntiCheat(...);
};
```

Three EAC SDK enum types used by the launcher callbacks:
`EAC_ModuleDownloadProgressResult`, `EAC_ProtectedGameLaunchResult`, `EAC_PromptResponse`.

Null-client fallback triggers (three conditions):

1. Debug env var set: `EOS_USE_ANTICHEATCLIENTNULL`
2. CDN unreachable: "Could not reach the Easy Anti-Cheat CDN, launching with null client, result code: %u"
3. Explicit request: "Launching with null client due to an explicit request."

Backend kill switch message: `Anti-cheat service disabled on backend.` — Epic can disable anti-cheat per deployment from the backend.

Statically linked libs confirmed in the launcher: **SDL2** (180+ SDL_ strings), **libcurl** (CURL_SSL_BACKEND, CURL_SSLVERSION, CURLOPT_SSLVERSION), **OpenSSL** (OPENSSL_CONF, siphash, CMS_digest_verify).

Telemetry AppIDs:
- EOS SDK: `AppID=EOSSDK.AntiCheatExt.Launcher`
- Legacy: `AppID=easyanticheat`

---

## Fortnite EAC launcher env vars cracked

Four dev / override env vars discovered in the launcher string table:

### 1. `EOS_USE_ANTICHEATCLIENTNULL`

When present, launcher uses the null client (no-op anti-cheat). Byte string:

> "Debug environment variable (%s) was present, launching with null client.
>  To use the live module, remove the environment variable."

This is an effective **bypass of client-side anti-cheat** when set. Developer feature.

### 2. `EOS_ANTICHEAT_BOOTSTRAPPER_IMMEDIATE_EXIT_ON_ERROR`

Launcher exits immediately on error instead of showing the GUI error dialog.
Useful for CI / automation.

### 3. `EOS_ANTICHEAT_BOOTSTRAPPER_PROMPT_RESPONSE`

Pre-sets the response to any user prompt. Handles module download, signature
verification failure, and launch-with-null-client confirmation dialogs.

### 4. `EOS_ANTICHEAT_BOOTSTRAPPER_RUN_IN_HEADLESS_MODE`

Run without GUI — enables server-side / headless anti-cheat validation or
command-line-only invocations.

Signature override string: `"Module signature verification failed but is being overridden by '%s'"` — the overriding mechanism name is a format argument, likely a command-line / env flag such as `eac_allow_unsigned`.

---

## Fortnite EAC certs + errors (Nov 20 2026 enum)

### Certificates/base.cer — Fortnite's EAC signing certificate

Path: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\Certificates\base.cer`
Size: 1,140 bytes (DER-encoded X.509)

Parsed:

```
Subject:    CN=prod-fn                 (matches productid in Settings.json)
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

Epic operates an internal PKI called **"Anti-Cheat Integrity"** under their "Online Services" organizational unit. Hierarchy:

```
Anti-Cheat Integrity Root CA (not in this file; issued the intermediate)
  Anti-Cheat Integrity Intermediate CA1
    CN=prod-fn (this cert, 2023-2083 validity)
      per-module certs it can issue, pathLength=1->0
```

### Certificates/runtime.conf

1,108 bytes. High-entropy binary blob (256/256 unique bytes). First 16 bytes:
`86 87 49 30 a2 6e a2 34 4f 0f 2b e1 55 17 9e 41`
SHA-256: `23355cbed29a1b5fe44f09786f0ecb94d8e235552c0f5bc7e7c4763113c1d72e`

No standard magic match. Likely an encrypted runtime configuration signed by prod-fn's private key, loaded by the launcher for per-deployment EAC config.

### Complete error code enumeration (byte-verified from `Localization/en_us.cfg`, 10,942 B)

**`game_error` — runtime cheat detection:**

| Key | English string |
|---|---|
| error_catalogue_corrupted | "Corrupt Easy Anti-Cheat Hash Catalogue" |
| error_catalogue_not_found | "Easy Anti-Cheat Hash Catalogue not found" |
| error_certificate_revoked | "EAC index certificate revoked" |
| error_corrupted_memory | "Corrupted memory" |
| error_corrupted_network | "Corrupted packet flow" |
| error_file_forbidden | "Unknown game file" |
| error_file_not_found | "Missing required file" |
| error_file_version | "Unknown file version" |
| error_module_forbidden | "Forbidden module" |
| error_system_configuration | "Forbidden system configuration" |
| error_system_version | "Untrusted system file" |
| error_tool_forbidden | "Forbidden tool" |
| error_violation | "Internal anti-cheat error" |
| error_virtual | "Cannot run under Virtual Machine" |
| executable_not_hashed | "Could not locate game executable entry in the catalogue" |
| error_missing_secure_core_feature | "{0} is required to play" |
| error_service_unavailable | "Easy Anti-Cheat service is unavailable" |

**`launcher_error` — startup anti-tamper blocks (Windows):**

| Key | Blocks |
|---|---|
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

**`launcher_error` — hardware/platform:**

| Key | Requires |
|---|---|
| error_unsupported_hvci | VBS requires TPM+Secure Boot |
| error_unsupported_hyperv | Hyper-V requires VBS |
| error_win10_required | Windows 10+ |
| error_winupdate_required | May 2020 Update or newer |
| error_unsupported_arm64 | ARM64 CPU not supported |
| error_arm64_not_supported_for_game | ARM64 not supported per-game |
| error_unsupported_machine_arch | Unknown arch |
| error_memory | Insufficient RAM |
| error_disk_space | Insufficient disk |

**`launcher_error` — Linux / Steam Deck:**

| Key | Requires |
|---|---|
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

**`launcher_error` — network / CDN:**

| Key | Means |
|---|---|
| error_connection | CDN connect failed |
| error_dns | DNS resolve failed |
| error_connection_failed | Generic connection fail |
| error_dns_resolve_failed | DNS resolve to proxy failed |
| error_dns_connection_failed | CDN connection failed (Curl code) |
| error_http_response | HTTP error from CDN |

**`launcher_error` — module load:**

| Key | Means |
|---|---|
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

**`launcher_error` — other:**

| Key | Means |
|---|---|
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

**`setup_error` — installation blocks:**

| Key | Means |
|---|---|
| error_encrypted | EAC install folder encrypted (BitLocker?) |
| error_not_installed | EAC not installed |
| error_registry | No registry access |
| error_rights | Insufficient privileges |
| error_service | Service create failed |
| error_system | System32 access denied |

---

## EOS AntiCheat exports (full list)

**55 total `EOS_AntiCheat*` exports**; **27 `EOS_AntiCheatClient_*`** + **28 `EOS_AntiCheatServer_*`** + **0 `EOS_AntiCheatCommon_*`**. All thunks are `test rcx,rcx; mov rax,[rcx]; mov rax,[rax]; call [rax+SLOT]`.

### `EOS_AntiCheatClient_*` (27 exports, all slots 0x0..0xd0 at 0x8 stride)

| export | rva | va | slot |
|---|---|---|---|
| `EOS_AntiCheatClient_AddNotifyMessageToServer` | 0xe74c00 | `0x180e74c00` | 0x0 |
| `EOS_AntiCheatClient_RemoveNotifyMessageToServer` | 0xe74c70 | `0x180e74c70` | 0x8 |
| `EOS_AntiCheatClient_AddNotifyMessageToPeer` | 0xe74cd0 | `0x180e74cd0` | 0x10 |
| `EOS_AntiCheatClient_RemoveNotifyMessageToPeer` | 0xe74d40 | `0x180e74d40` | 0x18 |
| `EOS_AntiCheatClient_AddNotifyPeerActionRequired` | 0xe74da0 | `0x180e74da0` | 0x20 |
| `EOS_AntiCheatClient_RemoveNotifyPeerActionRequired` | 0xe74e10 | `0x180e74e10` | 0x28 |
| `EOS_AntiCheatClient_AddNotifyPeerAuthStatusChanged` | 0xe74e70 | `0x180e74e70` | 0x30 |
| `EOS_AntiCheatClient_RemoveNotifyPeerAuthStatusChanged` | 0xe74ee0 | `0x180e74ee0` | 0x38 |
| `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` | 0xe74f40 | `0x180e74f40` | 0x40 |
| `EOS_AntiCheatClient_RemoveNotifyClientIntegrityViolated` | 0xe74fb0 | `0x180e74fb0` | 0x48 |
| `EOS_AntiCheatClient_BeginSession` | 0xe75010 | `0x180e75010` | 0x50 |
| `EOS_AntiCheatClient_EndSession` | 0xe75080 | `0x180e75080` | 0x58 |
| `EOS_AntiCheatClient_PollStatus` | 0xe750f0 | `0x180e750f0` | 0x60 |
| `EOS_AntiCheatClient_GetSystemConfig` | 0xe75160 | `0x180e75160` | 0x68 |
| `EOS_AntiCheatClient_Reserved02` | 0xe751d0 | `0x180e751d0` | 0x70 |
| `EOS_AntiCheatClient_GetModuleBuildId` | 0xe75240 | `0x180e75240` | 0x78 |
| `EOS_AntiCheatClient_GetSystemRequirementStatus` | 0xe752b0 | `0x180e752b0` | 0x80 |
| `EOS_AntiCheatClient_GetPersistentSetting` | 0xe75330 | `0x180e75330` | 0x88 |
| `EOS_AntiCheatClient_SetPersistentSetting` | 0xe753a0 | `0x180e753a0` | 0x90 |
| `EOS_AntiCheatClient_AddExternalIntegrityCatalog` | 0xe75410 | `0x180e75410` | 0x98 |
| `EOS_AntiCheatClient_ReceiveMessageFromServer` | 0xe75480 | `0x180e75480` | 0xa0 |
| `EOS_AntiCheatClient_GetProtectMessageOutputLength` | 0xe754f0 | `0x180e754f0` | 0xa8 |
| `EOS_AntiCheatClient_ProtectMessage` | 0xe75560 | `0x180e75560` | 0xb0 |
| `EOS_AntiCheatClient_UnprotectMessage` | 0xe755e0 | `0x180e755e0` | 0xb8 |
| `EOS_AntiCheatClient_RegisterPeer` | 0xe75660 | `0x180e75660` | 0xc0 |
| `EOS_AntiCheatClient_UnregisterPeer` | 0xe756d0 | `0x180e756d0` | 0xc8 |
| `EOS_AntiCheatClient_ReceiveMessageFromPeer` | 0xe75740 | `0x180e75740` | 0xd0 |

### `EOS_AntiCheatServer_*` (28 exports, slots 0x0..0xd8)

| export | rva | va | slot |
|---|---|---|---|
| `EOS_AntiCheatServer_AddNotifyMessageToClient` | 0xe757b0 | `0x180e757b0` | 0x0 |
| `EOS_AntiCheatServer_RemoveNotifyMessageToClient` | 0xe75820 | `0x180e75820` | 0x8 |
| `EOS_AntiCheatServer_AddNotifyClientActionRequired` | 0xe75880 | `0x180e75880` | 0x10 |
| `EOS_AntiCheatServer_RemoveNotifyClientActionRequired` | 0xe758f0 | `0x180e758f0` | 0x18 |
| `EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged` | 0xe75950 | `0x180e75950` | 0x20 |
| `EOS_AntiCheatServer_RemoveNotifyClientAuthStatusChanged` | 0xe759c0 | `0x180e759c0` | 0x28 |
| `EOS_AntiCheatServer_BeginSession` | 0xe75a20 | `0x180e75a20` | 0x30 |
| `EOS_AntiCheatServer_EndSession` | 0xe75a90 | `0x180e75a90` | 0x38 |
| `EOS_AntiCheatServer_RegisterClient` | 0xe75b00 | `0x180e75b00` | 0x40 |
| `EOS_AntiCheatServer_UnregisterClient` | 0xe75b70 | `0x180e75b70` | 0x48 |
| `EOS_AntiCheatServer_ReceiveMessageFromClient` | 0xe75be0 | `0x180e75be0` | 0x50 |
| `EOS_AntiCheatServer_SetClientDetails` | 0xe75c50 | `0x180e75c50` | 0x58 |
| `EOS_AntiCheatServer_SetGameSessionId` | 0xe75cc0 | `0x180e75cc0` | 0x60 |
| `EOS_AntiCheatServer_SetClientNetworkState` | 0xe75d30 | `0x180e75d30` | 0x68 |
| `EOS_AntiCheatServer_GetProtectMessageOutputLength` | 0xe75da0 | `0x180e75da0` | 0x70 |
| `EOS_AntiCheatServer_ProtectMessage` | 0xe75e10 | `0x180e75e10` | 0x78 |
| `EOS_AntiCheatServer_UnprotectMessage` | 0xe75e80 | `0x180e75e80` | 0x80 |
| `EOS_AntiCheatServer_RegisterEvent` | 0xe75f00 | `0x180e75f00` | 0x88 |
| `EOS_AntiCheatServer_LogEvent` | 0xe75f70 | `0x180e75f70` | 0x90 |
| `EOS_AntiCheatServer_LogGameRoundStart` | 0xe75fe0 | `0x180e75fe0` | 0x98 |
| `EOS_AntiCheatServer_LogGameRoundEnd` | 0xe76050 | `0x180e76050` | 0xa0 |
| `EOS_AntiCheatServer_LogPlayerSpawn` | 0xe760c0 | `0x180e760c0` | 0xa8 |
| `EOS_AntiCheatServer_LogPlayerDespawn` | 0xe76130 | `0x180e76130` | 0xb0 |
| `EOS_AntiCheatServer_LogPlayerRevive` | 0xe761a0 | `0x180e761a0` | 0xb8 |
| `EOS_AntiCheatServer_LogPlayerTick` | 0xe76210 | `0x180e76210` | 0xc0 |
| `EOS_AntiCheatServer_LogPlayerUseWeapon` | 0xe76280 | `0x180e76280` | 0xc8 |
| `EOS_AntiCheatServer_LogPlayerUseAbility` | 0xe762f0 | `0x180e762f0` | 0xd0 |
| `EOS_AntiCheatServer_LogPlayerTakeDamage` | 0xe76360 | `0x180e76360` | 0xd8 |

Both client and server share identical slot offsets (0x0..0xd0 at stride 0x8) — they are two separate interface vtables living at separate base VAs. No E8 intra-module callers to any `EOS_AntiCheat*` thunk — thunks are externally dispatched only.

---

## EOS API names

Byte-grep for identifiers starting with `EOS_` across all PEs:

| binary | unique EOS_* names |
|---|---:|
| driver | 0 |
| bdll | 0 |
| adll | 0 |
| eossdk | 3104 |
| launcher | 4 |
| svc | 0 |
| **union** | **2129** |

Top family prefixes in eossdk: `EOS_Lobby_*` (156), `EOS_PartiesInternal_*` (150), `EOS_TextChatClient_*` (147), `EOS_Matchmaking_*` (125), `EOS_InventoryItem_*` (120), `EOS_Ecom_*` (117), `EOS_Platform_*` (117), `EOS_Sessions_*` (114), `EOS_Connect_*` (107), `EOS_UI_*` (98), `EOS_RTCAudio_*` (92), `EOS_Auth_*` (91), `EOS_K3S_*` (81), `EOS_Inventory_*` (65), `EOS_Presence_*` (64).

Launcher — full list (4 names):

- `EOS_ANTICHEAT_BOOTSTRAPPER_IMMEDIATE_EXIT_ON_ERROR`
- `EOS_ANTICHEAT_BOOTSTRAPPER_PROMPT_RESPONSE`
- `EOS_ANTICHEAT_BOOTSTRAPPER_RUN_IN_HEADLESS_MODE`
- `EOS_USE_ANTICHEATCLIENTNULL`

---

## EOS Platform Interface tree

Factory exports: `EOS_Platform_Get*Interface` (**42** factories; **55** `EOS_Platform_*` thunks total). Each factory does:

```
test rcx,rcx
mov  rax,[rcx]
mov  rax,[rax]
call [rax+SLOT]
```

Platform-vtable candidates (full slot-signature match): **141**.

### Full Platform `Get*Interface` -> vtable slot map

| family | export | slot |
|---|---|---|
| Achievements | `EOS_Platform_GetAchievementsInterface` | 0xc0 |
| **AntiCheatClient** | `EOS_Platform_GetAntiCheatClientInterface` | **0xe0** |
| **AntiCheatServer** | `EOS_Platform_GetAntiCheatServerInterface` | **0xe8** |
| Auth | `EOS_Platform_GetAuthInterface` | 0x58 |
| Connect | `EOS_Platform_GetConnectInterface` | 0x60 |
| CustomInvites | `EOS_Platform_GetCustomInvitesInterface` | 0x148 |
| EULATracking | `EOS_Platform_GetEULATrackingInterface` | 0x178 |
| Ecom | `EOS_Platform_GetEcomInterface` | 0x68 |
| EpicConnect | `EOS_Platform_GetEpicConnectInterface` | 0x180 |
| FeatureOverride | `EOS_Platform_GetFeatureOverrideInterface` | 0x168 |
| Friends | `EOS_Platform_GetFriendsInterface` | 0x78 |
| GameClips | `EOS_Platform_GetGameClipsInterface` | 0x150 |
| IntegratedPlatform | `EOS_Platform_GetIntegratedPlatformInterface` | 0x158 |
| Inventory | `EOS_Platform_GetInventoryInterface` | 0x138 |
| K3S | `EOS_Platform_GetK3SInterface` | 0x120 |
| KWS | `EOS_Platform_GetKWSInterface` | 0x118 |
| Leaderboards | `EOS_Platform_GetLeaderboardsInterface` | 0xd0 |
| Lobby | `EOS_Platform_GetLobbyInterface` | 0x90 |
| Matchmaking | `EOS_Platform_GetMatchmakingInterface` | 0x170 |
| Metrics | `EOS_Platform_GetMetricsInterface` | 0x50 |
| Moderation | `EOS_Platform_GetModerationInterface` | 0x160 |
| Mods | `EOS_Platform_GetModsInterface` | 0xd8 |
| Parties | `EOS_Platform_GetPartiesInterface` | 0x188 |
| PartiesInternal | `EOS_Platform_GetPartiesInternalInterface` | 0x190 |
| PlayerDataStorage | `EOS_Platform_GetPlayerDataStorageInterface` | 0xb0 |
| PlayerLease | `EOS_Platform_GetPlayerLeaseInterface` | 0x198 |
| Presence | `EOS_Platform_GetPresenceInterface` | 0x80 |
| ProgressionSnapshot | `EOS_Platform_GetProgressionSnapshotInterface` | 0x100 |
| RTC | `EOS_Platform_GetRTCInterface` | 0xa0 |
| RTCAdmin | `EOS_Platform_GetRTCAdminInterface` | 0xa8 |
| Reports | `EOS_Platform_GetReportsInterface` | 0x108 |
| Sanctions | `EOS_Platform_GetSanctionsInterface` | 0x110 |
| Sessions | `EOS_Platform_GetSessionsInterface` | 0x88 |
| Stats | `EOS_Platform_GetStatsInterface` | 0xc8 |
| TextChatClient | `EOS_Platform_GetTextChatClientInterface` | 0xf0 |
| TextChatServer | `EOS_Platform_GetTextChatServerInterface` | 0xf8 |
| TextToSpeech | `EOS_Platform_GetTextToSpeechInterface` | 0x128 |
| TitleStorage | `EOS_Platform_GetTitleStorageInterface` | 0xb8 |
| UI | `EOS_Platform_GetUIInterface` | 0x70 |
| UserInfo | `EOS_Platform_GetUserInfoInterface` | 0x98 |
| Weblinks | `EOS_Platform_GetWeblinksInterface` | 0x130 |
| WorldInventory | `EOS_Platform_GetWorldInventoryInterface` | 0x140 |

### Non-factory Platform slots (also in same vtable)

| slot | export |
|---|---|
| 0x48 | `EOS_Platform_Tick` |
| 0x1a8 | `EOS_Platform_GetActiveCountryCode` |
| 0x1b8 | `EOS_Platform_GetActiveLocaleCode` |
| 0x1c0 | `EOS_Platform_GetOverrideCountryCode` |
| 0x1c8 | `EOS_Platform_GetOverrideLocaleCode` |
| 0x1d0 | `EOS_Platform_SetOverrideCountryCode` |
| 0x1d8 | `EOS_Platform_SetOverrideLocaleCode` |
| 0x1e0 | `EOS_Platform_CheckForLauncherAndRestart` |
| 0x1e8 | `EOS_Platform_GetDesktopCrossplayStatus` |
| 0x1f0 | `EOS_Platform_SetApplicationStatus` |
| 0x1f8 | `EOS_Platform_GetApplicationStatus` |
| 0x200 | `EOS_Platform_SetNetworkStatus` |
| 0x208 | `EOS_Platform_GetNetworkStatus` |

### AntiCheat sub-interface pins

| family | pinned sub-interface vtable | width (slots) | public exports |
|---|---|---|---|
| AntiCheatClient | `0x181bb4a90` | 53 | 27 |
| **AntiCheatServer** | **`0x181bb4b80`** | **23** | **28** |
| AntiCheatCommon | _unresolved_ | 0 | 0 |

Trace evidence for AntiCheatServer `GetAntiCheatServerInterface` (slot 0xe8):

```
PlatformVT=0x181bb57d0  slot[0xE8]=0x180a30c10  LEA@0x180a30c4d -> vtable=0x181bb4bb0
PlatformVT=0x181bb5e48  slot[0xE8]=0x180a2d150  LEA@0x180a2d175 -> vtable=0x181bb5ef0
PlatformVT=0x181bb0b20  slot[0xE8]=0x180a469c0  LEA@0x180a46b8c -> vtable=0x181bb4c58
PlatformVT=0x181bc1e80  slot[0xE8]=0x180a28eb0  LEA@0x180a28f10 -> vtable=0x181bb4b80
PlatformVT=0x181bc2158  slot[0xE8]=0x180aa59d0  LEA@0x180aa5a06 -> vtable=0x181bb5e58
```

Factory disasm `EOS_Platform_GetAntiCheatServerInterface` @ RVA `0xe8fca0` (VA `0x180e8fca0`):

```asm
0x180e8fca0: 4883ec28         sub      rsp, 0x28
0x180e8fca4: 4885c9           test     rcx, rcx
0x180e8fca7: 7515             jne      0x180e8fcbe
0x180e8fca9: 803d900ce80102   cmp      byte ptr [rip+0x1e80c90], 2
0x180e8fcb0: 7205             jb       0x180e8fcb7
0x180e8fcb2: e819000000       call     0x180e8fcd0
0x180e8fcb7: 33c0             xor      eax, eax
0x180e8fcb9: 4883c428         add      rsp, 0x28
0x180e8fcbd: c3               ret      
0x180e8fcbe: 488b09           mov      rcx, qword ptr [rcx]
0x180e8fcc1: 488b01           mov      rax, qword ptr [rcx]
0x180e8fcc4: ff90e8000000     call     qword ptr [rax + 0xe8]
0x180e8fcca: 4883c428         add      rsp, 0x28
0x180e8fcce: c3               ret      
```

---

## Fortnite EOSSDK API complete

Byte-verified totals:

- **1,086 total exports** in `EOSSDK-Win64-Shipping.dll`
- **57 `EOS_AntiCheat*` exports** (the complete anti-cheat API)
- 29 import DLLs, 505 import functions total
- Statically linked with MSVCP140 + VCRUNTIME140

### Platform interface getters (2)

```c
EOS_Platform_GetAntiCheatClientInterface(EOS_HPlatform) -> EOS_HAntiCheatClient
EOS_Platform_GetAntiCheatServerInterface(EOS_HPlatform) -> EOS_HAntiCheatServer
```

### Client-side API (28 exports)

**Session lifecycle:** `BeginSession`, `EndSession`.

**Peer registration (P2P mode):** `RegisterPeer`, `UnregisterPeer`.

**Status polling / event callbacks:** `PollStatus`, `AddNotifyClientIntegrityViolated` (the cheat-detection callback), `AddNotifyPeerActionRequired`, `AddNotifyPeerAuthStatusChanged`, `AddNotifyMessageToPeer`, `AddNotifyMessageToServer`. Each has a `Remove*` counterpart.

**Message protection:** `ProtectMessage`, `UnprotectMessage`, `GetProtectMessageOutputLength`.

**Inbound:** `ReceiveMessageFromPeer`, `ReceiveMessageFromServer`.

**Config:** `GetPersistentSetting` / `SetPersistentSetting`, `GetSystemConfig`, `GetSystemRequirementStatus` (HW requirements check), `GetModuleBuildId`.

**External integrity:** `AddExternalIntegrityCatalog` (add custom cheat signatures).

**Reserved:** `Reserved02`.

### Server-side API (28 exports)

**Session lifecycle:** `BeginSession`, `EndSession`.

**Client registration:** `RegisterClient`, `UnregisterClient`, `SetClientDetails`, `SetClientNetworkState`.

**Game event logging (called every game tick / event):**
`LogEvent`, `LogGameRoundStart`, `LogGameRoundEnd`, `LogPlayerSpawn`, `LogPlayerDespawn`, `LogPlayerRevive`, `LogPlayerTakeDamage`, `LogPlayerTick`, `LogPlayerUseAbility`, `LogPlayerUseWeapon`, `RegisterEvent`.

**Session identity:** `SetGameSessionId`.

**Message protection:** `ProtectMessage`, `UnprotectMessage`, `GetProtectMessageOutputLength`.

**Status callbacks:** `AddNotifyClientActionRequired` (kick/ban), `AddNotifyClientAuthStatusChanged`, `AddNotifyMessageToClient`. Each has `Remove*` counterpart.

**Inbound:** `ReceiveMessageFromClient`.

---

## TLS callbacks

Two TLS callbacks discovered in `EOSSDK-Win64-Shipping.dll`:

### Callback VA `0x181a6d630`

```asm
0x181a6d630  83fa02                 cmp     edx, 2
0x181a6d633  7560                   jne     0x181a6d695
0x181a6d635  48895c2408             mov     [rsp+8], rbx
0x181a6d63a  57                     push    rdi
0x181a6d63b  4883ec20               sub     rsp, 0x20
0x181a6d63f  8b0db7962601           mov     ecx, [rip+0x12696b7]
0x181a6d645  65488b042558000000     mov     rax, gs:[0x58]
0x181a6d64e  ba38000000             mov     edx, 0x38
0x181a6d653  488b04c8               mov     rax, [rax+rcx*8]
0x181a6d657  803c1001               cmp     byte [rax+rdx], 1
0x181a6d65b  742e                   je      0x181a6d68b
0x181a6d65d  c6041001               mov     byte [rax+rdx], 1
0x181a6d661  488d1d70030100         lea     rbx, [rip+0x10370]
0x181a6d668  488d3d69030100         lea     rdi, [rip+0x10369]
...
0x181a6d674  488b03                 mov     rax, [rbx]
0x181a6d677  4885c0                 test    rax, rax
0x181a6d67a  7406                   je      0x181a6d682
0x181a6d67c  ff152ebb0000           call    [rip+0xbb2e]
0x181a6d682  4883c308               add     rbx, 8
0x181a6d686  483bdf                 cmp     rbx, rdi
0x181a6d689  75e9                   jne     0x181a6d674
0x181a6d68b  488b5c2430             mov     rbx, [rsp+0x30]
0x181a6d690  4883c420               add     rsp, 0x20
0x181a6d694  5f                     pop     rdi
0x181a6d695  c3                     ret
```

Fires only on `DLL_PROCESS_DETACH` (`cmp edx, 2`). Walks a per-thread TLS slot table and calls registered callbacks (indirect through `[rip+0xbb2e]`).

### Callback VA `0x181a6dd40`

```asm
0x181a6dd40  4883ec28           sub     rsp, 0x28
0x181a6dd44  83fa03             cmp     edx, 3        ; DLL_THREAD_DETACH
0x181a6dd47  7408               je      0x181a6dd51
0x181a6dd49  85d2               test    edx, edx      ; DLL_PROCESS_ATTACH (0)
0x181a6dd4b  0f857f000000       jne     0x181a6ddd0
0x181a6dd51  8b0da58f2601       mov     ecx, [rip+0x1268fa5]
0x181a6dd57  65488b042558000000 mov     rax, gs:[0x58]
0x181a6dd60  4889742438         mov     [rsp+0x38], rsi
0x181a6dd65  ba40000000         mov     edx, 0x40
0x181a6dd6a  48897c2420         mov     [rsp+0x20], rdi
0x181a6dd6f  488b34c8           mov     rsi, [rax+rcx*8]
0x181a6dd73  4803f2             add     rsi, rdx
0x181a6dd76  488b3e             mov     rdi, [rsi]
0x181a6dd79  4885ff             test    rdi, rdi
0x181a6dd7c  7448               je      0x181a6ddc6
...
0x181a6dd90  488b44df10         mov     rax, [rdi+rbx*8+0x10]
0x181a6dd98  7406               je      0x181a6dda0
0x181a6dd9a  ff1510b40000       call    [rip+0xb410]
...
```

Fires on either `DLL_PROCESS_ATTACH` (0) or `DLL_THREAD_DETACH` (3). Walks a per-thread table, frees TLS entries, releases chain via `call 0x181a6e208`.

Neither callback contains anti-cheat enforcement logic directly — they are the standard EOSSDK TLS-cleanup callbacks for its per-thread allocator.

---

## Delay-import stub analysis

Stub at `0x181a6e1a8` (section `.text`) — the shared delay-import jump-table thunk:

```asm
0x181a6e1a8: ff2572a70000     jmp qword ptr [rip + 0xa772]
0x181a6e1ae: ff257ca70000     jmp qword ptr [rip + 0xa77c]
0x181a6e1b4: ff2586a70000     jmp qword ptr [rip + 0xa786]
0x181a6e1ba: ff2590a70000     jmp qword ptr [rip + 0xa790]
... (continues for many entries)
```

Classification: standard jump-table thunk `jmp qword ptr [rip+disp32]`.

- Resolved jump target slot VA: `0x181a78920` (section `.rdata`)
- Slot value (8 bytes at that address): `0x2c60ec8`
- **IAT import name: `VCRUNTIME140.dll!_purecall`**

The stub is a bona-fide PE import thunk — the compiler emitted `jmp [IAT_slot]` so calls to that import compile to a near `call thunk`. On this Fortnite *client-side* EOSSDK build, the vtable slots for server-only `EOS_AntiCheatServer_*` methods are pointed straight at this thunk — a redirect to `_purecall`.

### Callers / vtable slots pointing at `0x181a6e1a8`

- `.rdata` 8-byte slots equal to `0x181a6e1a8`: **2576**
- `.text` RIP-relative references to `0x181a6e1a8`: **0**

### AntiCheatServer vtable slots stubbed to `0x181a6e1a8`

Walked `0x181bb4b80` for 48 slots. **23 slots point at the stub:**

| idx | off | slot_va | server API |
|---|---|---|---|
| 6 | 0x30 | `0x181bb4bb0` | BeginSession |
| 7 | 0x38 | `0x181bb4bb8` | EndSession |
| 11 | 0x58 | `0x181bb4bd8` | SetClientDetails |
| 12 | 0x60 | `0x181bb4be0` | SetGameSessionId |
| 13 | 0x68 | `0x181bb4be8` | SetClientNetworkState |
| 14 | 0x70 | `0x181bb4bf0` | GetProtectMessageOutputLength |
| 16 | 0x80 | `0x181bb4c00` | UnprotectMessage |
| 18 | 0x90 | `0x181bb4c10` | LogEvent |
| 19 | 0x98 | `0x181bb4c18` | LogGameRoundStart |
| 20 | 0xa0 | `0x181bb4c20` | LogGameRoundEnd |
| 21 | 0xa8 | `0x181bb4c28` | LogPlayerSpawn |
| 33..43, 47 | 0x108..0x158, 0x178 | tail slots | (unmapped) |

Interpretation: this Fortnite *client-side* EOSSDK build routes 23 server-only `EOS_AntiCheatServer_*` methods through the shared jump-table thunk, which resolves to `VCRUNTIME140.dll!_purecall`. A real dedicated-server build of EOSSDK-Win64-Shipping.dll would provide inline `.text` implementations for each of these slots (encryption, event logging, session lifecycle, etc.) instead of pointing them at the shared import thunk.

---

## Subject/Observer pattern

The SDK uses a classic Subject/Observer: each notification class is one Subject (vtable `0x181bb4930`, 128 slots), and each subscriber is a Holder in a per-Subject list. Fire walks the list, calling `[holder+0x18]` for each holder.

### 38 Subject sites

- Source DLL: `EOSSDK-Win64-Shipping.dll`
- ImageBase: `0x180000000`
- Generic `AddHolder`: `0x180a28920` (slot `0x260` of subject class `0x181bb4930`)
- Call-sites `call qword ptr [reg+0x260]` found: **38**
- Subject vtables with slot 0x260 == `AddHolder`: **1**

Every call site is a slot-indirect `call qword ptr [reg+0x260]`, not an `E8 rel32`. The qword slot resolves to the clone helper `0x180a28920`.

#### Subject vtable histogram

| rank | subject vtable | sites | fire slot | fire fn |
|---|---|---|---|---|
| 1 | `0x181bb4930` | 38 | 0xa0 | `0x180a12200` |

markers on fire fn `0x180a12200`: call_holder18=True, backward_branch=True.

#### Per-site enumeration (all 38)

| # | call VA | enclosing fn | export funneled |
|---|---|---|---|
| 1 | `0x1809eeea9` | `0x1809ee720` | AddNotifyClientActionRequired |
| 2 | `0x1809f9d09` | `0x1809f9b59` | AddNotifyClientActionRequired |
| 3 | `0x1809fa35b` | `0x1809fa1af` | AddNotifyClientActionRequired |
| 4 | `0x1809fec20` | `0x1809febe0` | AddNotifyClientActionRequired |
| 5 | `0x1809fee56` | `0x1809febe0` | AddNotifyClientActionRequired |
| 6 | `0x180a74aca` | `0x180a746d3` | AddNotifyClientActionRequired |
| 7 | `0x180a74b53` | `0x180a746d3` | AddNotifyClientActionRequired |
| 8 | `0x180a887cd` | `0x180a887b0` | AddNotifyClientActionRequired |
| 9 | `0x180a88955` | `0x180a88810` | AddNotifyClientActionRequired |
| 10 | `0x180ac0c2d` | `0x180ac0bb0` | AddNotifyClientActionRequired |
| 11 | `0x180adbf68` | `0x180adb877` | AddNotifyClientActionRequired |
| 12 | `0x180adbfed` | `0x180adb877` | AddNotifyClientActionRequired |
| 13 | `0x180ec7226` | `0x180ec714e` | AddNotifyClientActionRequired |
| 14 | `0x180eca6c8` | `0x180eca550` | AddNotifyClientActionRequired |
| 15 | `0x180ecad9a` | `0x180ecabd0` | AddNotifyClientActionRequired |
| 16 | `0x180ecb930` | `0x180ecb780` | AddNotifyClientActionRequired |
| 17 | `0x180f0f338` | `0x180f0f160` | AddNotifyClientActionRequired |
| 18 | `0x180f0fb93` | `0x180f0f920` | AddNotifyClientActionRequired |
| 19 | `0x180f10258` | `0x180f1000f` | AddNotifyClientActionRequired |
| 20 | `0x180fd8e1e` | `0x180fd8d80` | AddNotifyClientActionRequired |
| 21 | `0x180fd92e4` | `0x180fd9230` | AddNotifyClientActionRequired |
| 22 | `0x180fdce9c` | `0x180fdce10` | AddNotifyClientActionRequired |
| 23 | `0x180fde472` | `0x180fde3d0` | AddNotifyClientActionRequired |
| 24 | `0x180fdfcb7` | `0x180fdfc20` | AddNotifyClientActionRequired |
| 25 | `0x180fe113f` | `0x180fe10b0` | AddNotifyClientActionRequired |
| 26 | `0x180fe959b` | `0x180fe9580` | AddNotifyClientActionRequired |
| 27 | `0x181145fff` | `0x1811458d5` | AddNotifyClientActionRequired |
| 28 | `0x181166e44` | `0x181166e35` | AddNotifyClientActionRequired |
| 29 | `0x181285eb4` | `0x181285e84` | AddNotifyClientActionRequired |
| 30 | `0x1812c9e55` | `0x1812c954b` | AddNotifyClientActionRequired |
| 31 | `0x181461b6b` | `0x181461b45` | AddNotifyClientActionRequired |
| 32 | `0x181463414` | `0x1814633e0` | AddNotifyClientActionRequired |
| 33 | `0x18148177e` | `0x181481364` | AddNotifyClientActionRequired |
| 34 | `0x181484c2b` | `0x181484bfa` | AddNotifyClientActionRequired |
| 35 | `0x1814bb59a` | `0x1814bb370` | AddNotifyClientActionRequired |
| 36 | `0x1814be7f2` | `0x1814be300` | AddNotifyClientActionRequired |
| 37 | `0x1814c5d44` | `0x1814c551a` | AddNotifyClientActionRequired |
| 38 | `0x18163f82e` | `0x18163ed49` | AddNotifyClientActionRequired |

All 38 funnel into `EOS_AntiCheatServer_AddNotifyClientActionRequired`. Distinct subject-instance flavors (enclosing_fn, rcx-off): **36**.

### Subject constructors

Methodology: scan all executable sections for `lea rN,[rip+disp32]` whose target == `0x181bb4930`, pair each lea with next `mov [base+disp], rN` within 48 bytes. Head-store (`disp == 0`) = subject-instance constructor site.

Counters:

- raw lea sites: **2**
- paired lea+store (any offset): **2**
- head-store sites (vtable-at-obj+0 constructor sites): **2**
- non-head-store sites: **0**
- unpaired lea sites: **0**
- distinct enclosing constructor fns: **2**
- Stage-61 38-instance expected: **NO (2 vs 38)**

Constructor sites:

| # | enc fn | lea VA | store VA | base reg |
|---|---|---|---|---|
| 1 | `0x1809f1010` | `0x1809f1016` | `0x1809f1020` | rcx |
| 2 | `0x1809f10a0` | `0x1809f10a6` | `0x1809f10b0` | rcx |

Disasm of `0x1809f1010` (49 bytes):

```asm
0x1809f1010:  push    rbx
0x1809f1012:  sub     rsp, 0x20
0x1809f1016:  lea     rax, [rip + 0x11c3913]       ; -> 0x181bb4930
0x1809f101d:  mov     rbx, rcx
0x1809f1020:  mov     [rcx], rax                    ; *this = subject vtable
0x1809f1023:  test    dl, 1                         ; should-register flag
0x1809f1026:  je      0x1809f1038
0x1809f1028:  mov     rcx, [rip + 0x2350b39]        ; NotifyManager singleton ptr
0x1809f102f:  mov     rdx, rbx
0x1809f1032:  mov     rax, [rcx]
0x1809f1035:  call    [rax + 0x30]                  ; mgr->vtable[0x30](this) -> register
0x1809f1038:  mov     rax, rbx
0x1809f103b:  add     rsp, 0x20
0x1809f103f:  pop     rbx
0x1809f1040:  ret
```

`0x1809f10a0` follows an identical pattern but writes vtable `0x181bb5b78` (a sibling / sub-class). Both ctor fns are themselves slot 0 of their respective classes.

Interpretation: there are not 38 physical subject objects — there are a very small number of subject instances (likely 1 or 2, matching the 2 ctor fns) accessed via 38 different `AddHolder` call sites throughout the SDK. The 38 figure counts AddHolder call sites, not distinct subject allocations.

### Subject vtable (full)

Subject vtable `0x181bb4930` (section `.rdata`, file offset `0x1bb2930`), slot count **128**, 125/128 slots target `.text`. Holder base vtable is `0x181bb55e8`. Add-slot pin: `0x260`.

Operation-type histogram:

| op type | count |
|---|---|
| memcpy-ish | 36 |
| rtti | 30 |
| removeholder | 21 |
| stub-ret | 11 |
| destructor | 8 |
| unknown | 6 |
| fire | 6 |
| thunk | 2 |
| non-text | 2 |
| helper-call | 1 |
| allocator | 1 |
| stub-zero | 1 |
| addholder | 1 |
| null | 1 |
| clear | 1 |

Key slots:

| idx | offset | fn VA | op type | semantic |
|---|---|---|---|---|
| 0 | 0x0 | `0x1809f1010` | removeholder | RemoveHolder (candidate) |
| 20 | 0xa0 | `0x180a12200` | destructor/**fire** | fire-method (ref-count insn) |
| 46 | 0x170 | `0x180a28eb0` | fire | FIRE (fanout via holder[0x18]) |
| 69 | 0x228 | `0x180a12200` | destructor | ref-count insn |
| 72 | 0x240 | `0x180a28eb0` | fire | FIRE (fanout via holder[0x18]) |
| 73 | 0x248 | `0x180a2ee40` | removeholder | RemoveHolder (Remove family) |
| 74 | 0x250 | `0x180a1de30` | thunk | tail-call thunk |
| **76** | **0x260** | **`0x180a28920`** | **addholder** | **AddHolder (clone helper)** |
| 77 | 0x268 | `0x180a28d00` | memcpy-ish | pure memory op |
| 78 | 0x270 | `0x180a28eb0` | fire | FIRE (fanout via holder[0x18]) |
| 79 | 0x278 | `0x180a2b620` | destructor | ref-count |
| 82 | 0x290 | `0x180a305b0` | fire | FIRE (fanout via holder[0x18]) |
| 105 | 0x348 | `0x180a28ea0` | fire | FIRE (fanout via holder[0x18]) |
| 123 | 0x3d8 | `0x180a305b0` | fire | FIRE (fanout via holder[0x18]) |
| 124 | 0x3e0 | `0x180a30b30` | clear | Clear (teardown all holders) |

Add/Remove companion-slot pair map: slot 0x260 (AddHolder, `0x180a28920`) paired with slot 0x248 (RemoveHolder candidate, `0x180a2ee40`).

Holder base vtable `0x181bb55e8` first 16 slots:

| idx | offset | fn VA |
|---|---|---|
| 0 | 0x0 | `0x181a6e1a8` (jmp — delay-import) |
| 1 | 0x8 | `0x180a28d00` (lea rax,[rcx+8]; ret) |
| 2 | 0x10 | `0x180a28eb0` |
| 3 | 0x18 | `0x180a2b620` |
| 4 | 0x20 | `0x181a6e1a8` |
| 5 | 0x28 | `0x180a2d1b0` |
| 6 | 0x30 | `0x180a28eb0` |
| 7 | 0x38 | `0x180a35b20` |
| 8 | 0x40 | `0x180a35fb8` |
| 9 | 0x48 | `0x180a35f4c` |
| 10 | 0x50 | `0x180a35ecc` |
| 11 | 0x58 | `0x180a35d7c` |
| 12 | 0x60 | `0x180a35fe4` |
| 13 | 0x68 | `0x180a35fd8` |
| 14 | 0x70 | `0x180a35c24` |
| 15 | 0x78 | `0x180a35c24` |

Subject class signature (one char per slot, A=AddHolder R=RemoveHolder F=Fire C=Clear g=getter s=setter a=alloc d=dtor T=rtti t=thunk z=xor-ret r=ret h=helper m=memcpy 0=null X=non-text ?=unknown):

```
[0x000] RTThTTmRtrRm?rr?mrmmdmRTmmdRRmmm
[0x100] mRmmmmmmmmmmTTFRda?rr?mrmddRm?rr
[0x200] ?mrmmdzRFRtrAmFdTTFRRTTTTRTmTTTT
[0x300] RX0dRmmmRFRTTTTTTTTTTTXRRTRFCmmm
```

Relationship diagram — Subject -> List -> Holder -> Callback:

```text
  Subject instance (one of 38 using this class)
    [+0x00] vtable  = 0x181bb4930   <- this table (128 slots)
    [+0x??] list head / tail / size   (owned list of Holders)
    [+0x??] id_counter (next NotificationId)
    [+0x??] map(id -> Holder*)       (populated by AddHolder)

  vtable[0x260] AddHolder(subject, template)
      -> arena_alloc(0x28) via allocator-vtable[0x10]
      -> *(new_holder) = 0x181bb55e8  (holder base vtable)
      -> memcpy(new_holder, template, 0x28)
      -> link new_holder into subject.list
      -> return &new_holder[+8]  (user-visible NotificationId)

  vtable[??] RemoveHolder(subject, id)
      -> xor edx,edx; call [subject.vtable+0x30]  (map lookup)
      -> unlink + release holder back to arena

  vtable[??] FireAll(subject, event_args)
      -> for holder in subject.list:
             call qword ptr [holder+0x18]   (user callback trampoline)

  Holder entry layout (base vtable 0x181bb55e8)
    [+0x00] vtable       = 0x181bb55e8
    [+0x08] next/list ptr
    [+0x10] ClientData / user ptr
    [+0x18] callback fn pointer  <- FIRE invokes [holder+0x18]
    [+0x20] secondary ctx
```

---

## NotifyManager

Central subscriber-registry singleton used across every `EOS_AntiCheat*_AddNotify*` method (and every other EOS interface).

### Real vs Secondary

Two managers are active in the DLL — a **primary** that dispatches holder-list fires, and a **secondary** whose fn `0x180a305e0` hard-codes a reference to a sibling at `[rip+0x2311558]`. The two-level hierarchy:

```
  PRIMARY  singleton @ 0x182d1c9e8
    -> vtable @ 0x181cdf888  (top-level dispatch; 64 slots)
       -> sibling fn 0x180a305e0 forwards to:
  SECONDARY slot @ 0x182d41b68
    -> obj @ 0x182c7b328
    -> vtable @ 0x181c8cb40  (128 slots)
```

Primary (Stage 40 winner):

- singleton VA: `0x182d1c9e8` (section `.data`)
- vtable VA: `0x181cdf888` (section `.rdata`, 64 slots)
- FIRE slot: idx 4 (off `0x20`) -> fn `0x180a305b0`
- writers: 1, readers: 2, address-takers: 0
- total ranking score: 2501 (vs 1051 for arena singleton `0x182d41b68`)

Secondary:

- object VA: `0x182c7b328` (section `.data`)
- slot: `0x182d41b68` (section `.data`)
- vtable VA: `0x181c8cb40` (section `.rdata`, 128 slots)
- writer-source LEA: `0x180be8ab2` -> `0x182c7b328`
- writer site: `0x180be8ab9`: `mov [rip+0x21590a8], rax`
- writers: 1, readers: **54394**, address-takers: 0
- Secondary FIRE slot: idx 44 (off `0x160`) -> fn `0x180a28b90`

Comparison with primary vtable (Stage 40):

- primary vtable VA: `0x181cdf888` (slots: 78)
- secondary vtable VA: `0x181c8cb40` (slots: 128)
- shared offsets (both have fn at same offset): 78
- IDENTICAL slots (same fn at same offset): 0
- DIFFERENT slots (same offset, diff fn): 78
- shared fn VAs anywhere in both vtables: 6
- inferred relationship: **RELATED_SIBLINGS**

Secondary slot classification: `{'unknown': 119, 'fire-dispatch': 6, 'trampoline': 3}`.

### Singleton

Primary singleton VA: **`0x182d1c9e8`** (section `.data`).
Secondary slot VA: **`0x182d41b68`** (section `.data`) — the arena allocator / notify-manager singleton used across all `AddNotify*` methods.

Alternate / adjacent high-score singletons (writers+readers ranking):

| rank | singleton VA | #W | #R | vtable VA | slots | fire slot | score |
|---|---|---|---|---|---|---|---|
| 1 | `0x182d1c9e8` | 1 | 2 | `0x181cdf888` | 64 | `0x180a305b0` (off 0x20) | 2501 |
| 2 | `0x182d11390` | 1 | 1 | `0x181cdf888` | 64 | `0x180a305b0` (off 0x20) | 2501 |
| 3 | `0x182d41b68` | 1 | 54394 | `0x181c8cb40` | 64 | `0x180a28b90` (off 0x160) | 1051 |
| 4 | `0x182c8a4c0` | 1 | 0 | `0x181d27ce8` | 64 | `0x1816ef660` (off 0x8) | 1002 |
| 5 | `0x182d24c80` | 1 | 1 | `0x182b78d20` | 64 | `0x1818be980` (off 0x100) | 1002 |
| 6 | `0x182c8a890` | 1 | 0 | `0x181d2a5f0` | 11 | `0x18170b580` (off 0x10) | 1001 |
| 14 | `0x182d11490` | 2 | 1 | `0x181cdf538` | 64 | `0x1813666c0` (off 0x138) | 992 |

Reader site at `0x182d41b68` occurs **54,394** times across the DLL — proving it is the dispatch-wide notification manager referenced by every `AddNotify*`.

### Vtable (full)

NotifyManager primary vtable at `0x181cdf888` (section `.rdata`, file offset `0x1cdd888`), **64 slots**, 64/64 target `.text`.

Operation-type histogram:

| op type | count |
|---|---|
| memcpy-ish | 22 |
| destructor | 13 |
| helper-call | 11 |
| **fire** | **11** |
| rtti | 3 |
| stub-zero | 2 |
| thunk | 1 |
| remove-notify | 1 |

Full 64-slot table (key slots):

| slot | off | fn VA | op type | label |
|---|---|---|---|---|
| 0 | 0x0 | `0x181394550` | helper-call | helper wrapper (calls 0x181337220) |
| 1 | 0x8 | `0x1809dbeb0` | memcpy-ish | pure memory op |
| 2 | 0x10 | `0x180a00050` | stub-zero | xor eax,eax; ret |
| 3 | 0x18 | `0x180a2d1b0` | destructor | holder dtor/refcount |
| **4** | **0x20** | **`0x180a305b0`** | **fire** | **FIRE (fanout via holder[0x18])** |
| 5 | 0x28 | `0x1813bf0e0` | helper-call | helper wrapper |
| 6 | 0x30 | `0x181a6e1a8` | rtti | delay-import sled |
| 7 | 0x38 | `0x180a2d1b0` | destructor | holder dtor/refcount |
| 8 | 0x40 | `0x180a305b0` | fire | FIRE |
| 9 | 0x48 | `0x1813bf0e0` | helper-call | |
| 10 | 0x50 | `0x1813b7a00` | destructor | |
| 11 | 0x58 | `0x180a28d00` | memcpy-ish | |
| 12 | 0x60 | `0x180a305b0` | fire | FIRE |
| 20 | 0xa0 | `0x1813b1cc0` | destructor | |
| 22 | 0xb0 | `0x180a28eb0` | fire | FIRE |
| 26 | 0xd0 | `0x180a305b0` | fire | FIRE |
| 28 | 0xe0 | `0x181396890` | remove-notify | RemoveNotify (unlabelled) |
| 36 | 0x120 | `0x180a28eb0` | fire | FIRE |
| 40 | 0x140 | `0x180a28eb0` | fire | FIRE |
| 46 | 0x170 | `0x180a305b0` | fire | FIRE |
| 54 | 0x1b0 | `0x180a28eb0` | fire | FIRE |
| 58 | 0x1d0 | `0x180a305b0` | fire | FIRE |
| 62 | 0x1f0 | `0x180a28eb0` | fire | FIRE |

Pair-indexed mapping to Add/Remove exports (assigned in slot order to `add-notify` / `remove-notify`-typed slots):

| pair | AddNotify export | RemoveNotify export |
|---|---|---|
| 0 | `EOS_AntiCheatClient_AddNotifyMessageToServer` | `EOS_AntiCheatClient_RemoveNotifyMessageToServer` |
| 1 | `EOS_AntiCheatClient_AddNotifyMessageToPeer` | `EOS_AntiCheatClient_RemoveNotifyMessageToPeer` |
| 2 | `EOS_AntiCheatClient_AddNotifyPeerActionRequired` | `EOS_AntiCheatClient_RemoveNotifyPeerActionRequired` |
| 3 | `EOS_AntiCheatClient_AddNotifyPeerAuthStatusChanged` | `EOS_AntiCheatClient_RemoveNotifyPeerAuthStatusChanged` |
| 4 | `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` | `EOS_AntiCheatClient_RemoveNotifyClientIntegrityViolated` |
| 5 | `EOS_AntiCheatServer_AddNotifyMessageToClient` | `EOS_AntiCheatServer_RemoveNotifyMessageToClient` |
| 6 | `EOS_AntiCheatServer_AddNotifyClientActionRequired` | `EOS_AntiCheatServer_RemoveNotifyClientActionRequired` |
| 7 | `EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged` | `EOS_AntiCheatServer_RemoveNotifyClientAuthStatusChanged` |

Confirmed dispatch flow:

```
singleton @ 0x182d1c9e8
   vtable  @ 0x181cdf888  (this table)
   call [vtable+0x20] -> FIRE fn 0x180a305b0
     for (holder in list) call qword ptr [holder+0x18]
```

### AddNotify full trace

- Add impl VA: `0x180a28920`
- Holder vtable: `0x181bb55e8`
- Notify-manager singleton: `0x182d1c9e8`
- Arena allocator singleton: `0x182d41b68`

Public C API:

```c
typedef struct EOS_AntiCheatCommon_AddNotifyClientActionRequired_Options {
    int32_t ApiVersion;
} EOS_AntiCheatCommon_AddNotifyClientActionRequired_Options;

typedef uint64_t EOS_NotificationId;  // 0 == invalid

EOS_NotificationId EOS_AntiCheatClient_AddNotifyClientActionRequired(
    EOS_HAntiCheatClient Handle,                                   // rcx
    const EOS_AntiCheatCommon_AddNotifyClientActionRequired_Options* Options,  // rdx
    void* ClientData,                                              // r8
    EOS_AntiCheatCommon_OnClientActionRequiredCallback Fn);        // r9

void EOS_AntiCheatClient_RemoveNotifyClientActionRequired(
    EOS_HAntiCheatClient Handle,                                   // rcx
    EOS_NotificationId NotificationId);                            // rdx
```

AddNotifyClientActionRequired impl @ `0x180a28920` (32 instructions decoded):

```asm
0x180a28920: mov     qword ptr [rsp + 8], rbx
0x180a28925: push    rdi
0x180a28926: sub     rsp, 0x20
0x180a2892a: mov     rbx, rcx
0x180a2892d: mov     rdi, rdx
0x180a28930: mov     rcx, qword ptr [rip + 0x2319231]  ; arena singleton 0x182d41b68
0x180a28937: mov     edx, 0x28                          ; alloc size
0x180a2893c: mov     r8d, 8                             ; align
0x180a28942: mov     rax, qword ptr [rcx]
0x180a28945: call    qword ptr [rax + 0x10]             ; arena vtable[0x10] -> alloc
0x180a28948: mov     qword ptr [rdi], rax
0x180a2894b: mov     r8, rax
0x180a2894e: lea     rax, [rip + 0x118cc93]             ; holder base vtable 0x181bb55e8
0x180a28955: mov     qword ptr [r8], rax
0x180a28958: mov     rax, qword ptr [rbx + 8]
0x180a2895c: mov     qword ptr [r8 + 8], rax
0x180a28960: mov     rcx, qword ptr [rbx + 0x10]
0x180a28964: mov     qword ptr [r8 + 0x10], rcx
0x180a28968: test    rcx, rcx
0x180a2896b: je      0x180a28971
0x180a2896d: lock inc dword ptr [rcx + 0xc]
0x180a28971: mov     rcx, qword ptr [rbx + 0x18]
0x180a28975: lea     rax, [rip + 0x118c214]             ; final concrete-class vtable 0x181bb4b90
0x180a2897c: mov     qword ptr [r8 + 0x18], rcx
0x180a28980: mov     rcx, qword ptr [rbx + 0x20]
0x180a28984: mov     rbx, qword ptr [rsp + 0x30]
0x180a28989: mov     qword ptr [r8 + 0x20], rcx
0x180a2898d: mov     qword ptr [r8], rax                ; overwrite vtable with final one
0x180a28990: lea     rax, [r8 + 8]
0x180a28994: add     rsp, 0x20
0x180a28998: pop     rdi
0x180a28999: ret
```

Holder construction (field-by-field):

| site VA | base reg | off | source | semantics |
|---|---|---|---|---|
| `0x180a28955` | r8 | 0x0 | `lea rax, [rip+0x181bb55e8]` | holder vtable (holder+0x00) |

Verified field map:

```c
// 0x180a28920 is a *clone* helper: allocates a 0x28-byte holder through the
// arena allocator (singleton 0x182d41b68, slot 0x10) and copies 5 qwords at
// offsets 0x00..0x20 from the caller-supplied template (rcx) into the new
// holder. The vtable at +0 is first set to the holder-base vtable
// (0x181bb55e8), then overwritten with the final concrete-class vtable
// at the end of the function.

struct CallbackHolder {  // size = 0x28, align = 8
    void*     vtable;         // +0x00  initial = 0x181bb55e8
                              //         final   = 0x181bb4b90 (+0x118c214 from LEA)
    uint64_t  api_state;      // +0x08  <- template[+0x08]  (api version / tag)
    void*     ClientData;     // +0x10  <- template[+0x10]  (ref-counted via +0xC)
    void*     NotificationFn; // +0x18  <- template[+0x18]  (user callback)
    uint64_t  aux;            // +0x20  <- template[+0x20]  (list-link / state)
};
```

Verified holder-offset table:

| holder offset | field | evidence |
|---|---|---|
| 0x0 | vtable pointer (holder) | `mov [r8+0x0], &holder_vtable @ 0x180a28955` |
| 0x0 | final vtable overwrite (0x181bb4b90-class) | `lea rax,[rip+0x118c214]; mov [r8],rax @ 0x180a2898d` |
| 0x8 | api version / state qword | `mov rax,[rbx+8]; mov [r8+8],rax @ 0x180a2895c` |
| 0x10 | ClientData (via template[0x10]) | `mov rcx,[rbx+0x10]; mov [r8+0x10],rcx; lock inc [rcx+0xc] @ 0x180a28964` |
| 0x18 | NotificationFn user callback | `mov rcx,[rbx+0x18]; mov [r8+0x18],rcx @ 0x180a2897c` |
| 0x20 | list-link / aux qword | `mov rcx,[rbx+0x20]; mov [r8+0x20],rcx @ 0x180a28989` |

Selected RemoveImpl: `0x180a28eb0` (12 instructions):

```asm
0x180a28eb0: push    rbx
0x180a28eb2: sub     rsp, 0x20
0x180a28eb6: mov     rax, qword ptr [rcx]
0x180a28eb9: xor     edx, edx
0x180a28ebb: mov     rbx, rcx
0x180a28ebe: call    qword ptr [rax + 0x18]
0x180a28ec1: mov     rcx, qword ptr [rip + 0x2318ca0]
0x180a28ec8: mov     rdx, rbx
0x180a28ecb: mov     rax, qword ptr [rcx]
0x180a28ece: add     rsp, 0x20
0x180a28ed2: pop     rbx
0x180a28ed3: jmp     qword ptr [rax + 0x30]
```

Public-entry disasm sample (fn `0x180fdfc20`): after staging template fields on stack, loads subject vtable from `[rdi]` and `call qword ptr [rax + 0x260]` (the AddHolder slot) at `0x180fdfcb7`. Stack stores of `r8` (ClientData): `0x180fdfcdc` -> `[rbp+-0x50]`, `0x180fdfce0` -> `[rbp+-0x8]`.

End-to-end summary:

```text
user ---> EOS_AntiCheatClient_AddNotifyClientActionRequired(h, opts, cd, fn)
                   |                 (public export, rcx=h, rdx=opts, r8=cd, r9=fn)
                   v
              [vtable slot 0x10]  -->  impl @ 0x180a28920
                   |
                   +-- holder = arena_alloc(0x28)              via arena 0x182d41b68 slot 0x10
                   +-- holder[0x00]       = 0x181bb55e8
                   +-- id = NotifyManager(0x182d1c9e8)->Add(holder)
                   `-- return id

...later...

  signed-message verdict  -->  notify-manager FIRE slot 0x20 @ 0x180a305b0
                               for each holder in list:  call [holder+0x18](holder[0x10], info)

...and on teardown...

user ---> EOS_AntiCheatClient_RemoveNotifyClientActionRequired(h, id)
                   v
              [vtable slot 0x18]  -->  impl @ 0x180a28eb0
                   +-- NotifyManager(0x182d1c9e8)->RemoveById(id)
```

### 18 FireNotify trampolines

- Notify-fire entry VA: `0x181034330` (Stage 84 pin)
- Direct E8 callers found: **18**
- Distinct enclosing fns: **18**
- Labeled trampolines: **2 / 18**

| # | caller_va | enclosing_fn | event_label |
|---|---|---|---|
| 1 | `0x18100fd06` | `0x18100efa0` | <unlabeled> |
| 2 | `0x1810182f5` | `0x181017660` | <unlabeled> |
| 3 | `0x18101a8d4` | `0x181019ef0` | <unlabeled> |
| 4 | `0x18101c544` | `0x18101bb30` | <unlabeled> |
| 5 | `0x18101e2e4` | `0x18101d740` | <unlabeled> |
| 6 | `0x181022ad4` | `0x181022660` | <unlabeled> |
| 7 | `0x181024734` | `0x181024290` | <unlabeled> |
| 8 | `0x181036917` | `0x181036440` | <unlabeled> |
| 9 | `0x18103a4e9` | `0x181039f20` | **Lobby::PreShutdown** |
| 10 | `0x18103c948` | `0x18103bd90` | **Lobby::Tick** |
| 11 | `0x1810438ba` | `0x1810437bc` | <unlabeled> |
| 12 | `0x181043e8a` | `0x181043d8c` | <unlabeled> |
| 13 | `0x18104423a` | `0x18104413c` | <unlabeled> |
| 14 | `0x18104474a` | `0x18104464c` | <unlabeled> |
| 15 | `0x181044afa` | `0x1810449fc` | <unlabeled> |
| 16 | `0x181045b4a` | `0x181045a4c` | <unlabeled> |
| 17 | `0x18105a847` | `0x18105a2dc` | <unlabeled> |
| 18 | `0x181067278` | `0x181066e55` | <unlabeled> |

Matched strings:
- Trampoline #9 `0x18103a4e9` enclosing fn `0x181039f20` string refs at `0x181039f54`, `0x18103b154` -> `0x181c77948` "Epic::OnlineServices::FLobbyClient::PreShutdown"
- Trampoline #10 `0x18103c948` enclosing fn `0x18103bd90` string refs at `0x18103bde2`, `0x18103d5b1` -> `0x181c778e8` "Epic::OnlineServices::FLobbyClient::Tick"; also at `0x18103c44f` "HeartbeatLobby", `0x18103d0ec`/`0x18103d196` "RefreshRTCToken"

Notice: `0x181034330` is a **generic notify-manager helper** that operates on fields at offsets `[this+0x1b8]`, `[this+0x1c0]`, `[this+0x238]` (virtual slot), `[this+0x668]` (holder table, stride 0x20 via `shl rax, 5`), `[this+0x670]` (holder count), `[this+0x674]` (capacity), `[this+0x688]` (bitmap), `[this+0x698]`/`[this+0x69c]` (free list). Used across the EOS SDK by any subsystem that manages a notify-subject at those offsets — Lobby, Sessions, AntiCheat, etc. The 18 direct E8 callers are NOT AntiCheat-exclusive. Every trampoline loads a `[subject+0x668]` pointer before the call.

Event-type coverage check (server-side):

| event | observed in trampoline label |
|---|---|
| AddNotifyMessageToClient | no |
| AddNotifyClientActionRequired | no |
| AddNotifyClientAuthStatusChanged | no |

(Client-side expected events: AddNotifyMessageToServer, AddNotifyMessageToPeer, AddNotifyPeerActionRequired, AddNotifyPeerAuthStatusChanged, AddNotifyClientIntegrityViolated — none observed as labels on the 18 trampolines either.)

Cross-reference against AntiCheat AddNotify/RemoveNotify exports (total 16):

**AddNotify exports (8):**

| export | va |
|---|---|
| `EOS_AntiCheatClient_AddNotifyMessageToServer` | `0x180e74c00` |
| `EOS_AntiCheatClient_AddNotifyMessageToPeer` | `0x180e74cd0` |
| `EOS_AntiCheatClient_AddNotifyPeerActionRequired` | `0x180e74da0` |
| `EOS_AntiCheatClient_AddNotifyPeerAuthStatusChanged` | `0x180e74e70` |
| `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` | `0x180e74f40` |
| `EOS_AntiCheatServer_AddNotifyMessageToClient` | `0x180e757b0` |
| `EOS_AntiCheatServer_AddNotifyClientActionRequired` | `0x180e75880` |
| `EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged` | `0x180e75950` |

**RemoveNotify exports (8):**

| export | va |
|---|---|
| `EOS_AntiCheatClient_RemoveNotifyMessageToServer` | `0x180e74c70` |
| `EOS_AntiCheatClient_RemoveNotifyMessageToPeer` | `0x180e74d40` |
| `EOS_AntiCheatClient_RemoveNotifyPeerActionRequired` | `0x180e74e10` |
| `EOS_AntiCheatClient_RemoveNotifyPeerAuthStatusChanged` | `0x180e74ee0` |
| `EOS_AntiCheatClient_RemoveNotifyClientIntegrityViolated` | `0x180e74fb0` |
| `EOS_AntiCheatServer_RemoveNotifyMessageToClient` | `0x180e75820` |
| `EOS_AntiCheatServer_RemoveNotifyClientActionRequired` | `0x180e758f0` |
| `EOS_AntiCheatServer_RemoveNotifyClientAuthStatusChanged` | `0x180e759c0` |

Argument-write recipes (first few from the 18 trampolines, preceding `0x80` bytes before the E8 to `0x181034330`):

- **#1 call @ `0x18100fd06`** (enc fn `0x18100efa0`, 1423 insns):
  - `0x18100fcfb`: `lea r8,[rbp-0x60]`
  - `0x18100fcff`: `mov rcx,rsi`
  - `0x18100fd02`: `lea rdx,[rbp+0x10]`
- **#2 call @ `0x1810182f5`** (enc fn `0x181017660`, upstream callers 3 at `0x181016bbd`, `0x181016db6`, `0x1810359c4`)
- **#9 Lobby::PreShutdown** (enc fn `0x181039f20`):
  - `0x18103a4b3`: `mov rdx,[r8-0x100]`
  - `0x18103a4de`: `lea rdx,[rbp+0x48]`
  - `0x18103a4e2`: `mov rcx,[rbp+0x118]`
- **#10 Lobby::Tick** (enc fn `0x18103bd90`):
  - `0x18103c8ca`: `mov [rsp+0x48],rax`
  - `0x18103c93a`: `mov rcx,[rbp+0x58]`
  - `0x18103c93e`: `lea rdx,[rbp+0x1c8]`

### Real Fire deep

Candidate AntiCheat notify-fire trampolines scanned: **97** unique enclosing fns among **120** indirect `call [reg+0xa0]` sites. Highest-confidence trampoline analysis (Stage 108):

**Target fn: `0x18100efa0`** .. `0x1810106bd` (5917 bytes).

Prolog samples:

```asm
018100efa0: mov [rsp+0x18], rbx
018100efa5: push rbp; push rsi; push rdi; push r12-r15
018100efb0: lea rbp, [rsp-0x1b0]
018100efb8: sub rsp, 0x2b0
018100efbf: mov rax, [rip + 0x1c6357a]     ; cookie
018100efc6: xor rax, rsp
018100efc9: mov [rbp+0x1a0], rax           ; stack-cookie
...
018100f003: mov r15d, r12d
018100f006: mov rbx, [rax + 0x108]
018100f067: movsxd r8, r14d
018100f06a: add r8, r8
018100f06d: call 0x181a6e1c0               ; direct_call
```

Scoring summary for top 20 fire trampoline candidates:

| rank | fn | score | iter | fires | strs | vtbl | slots | enum |
|---|---|---|---|---|---|---|---|---|
| 1 | `0x181016520` | 23 | - | 3 | 0 | 3 | 7 | 17 |
| 2 | `0x18100efa0` | 15 | Y | 2 | 0 | 0 | 3 | 18 |
| 3 | `0x181013b90` | 15 | Y | 2 | 0 | 0 | 4 | 15 |
| 4 | `0x18103bd90` | 15 | Y | 3 | 0 | 0 | 6 | 17 |
| 5 | `0x18186cbc0` | 15 | Y | 1 | 0 | 0 | 32 | 5 |
| 6 | `0x181034330` | 11 | - | 0 | 0 | 0 | 22 | 19 |
| 7 | `0x181275d44` | 11 | - | 1 | 0 | 0 | 8 | 2 |
| 8 | `0x18136d8c2` | 11 | - | 1 | 0 | 0 | 6 | 4 |
| 9 | `0x1813d0ad1` | 11 | - | 0 | 0 | 0 | 3 | 5 |
| 10 | `0x18186e410` | 9 | - | 1 | 0 | 0 | 47 | 0 |

Iterator-pattern fns (stride-0x28 + holder+0x18 loads + fire-slot call):

| fn | score | stride insns | holder+0x18 loads | fire sites |
|---|---|---|---|---|
| `0x18100efa0` | 15 | 1 | 2 | 2 |
| `0x181013b90` | 15 | 1 | 1 | 2 |
| `0x18103bd90` | 15 | 1 | 6 | 3 |
| `0x18186cbc0` | 15 | 1 | 1 | 1 |

### Fire method carve

Fire method @ `0x180a12200` (subject vtable slot `0xa0`):

- Scan size: 0x800 bytes, 624 instructions decoded
- Callback invocations (`[reg+0x18]` call sites): **1**
- Stride-0x28 insns: **1**
- Back-edges: **3**
- CallbackInfo base register: `rax`
- CallbackInfo offsets written: 4 / 5
- Null-safety check sites: 1

Prolog & cookie:

```asm
0x180a12200:  push rbp; push rbx; push rsi; push rdi; push r12-r15
0x180a1220d:  mov rbp, rsp
0x180a12210:  sub rsp, 0x78
0x180a12214:  mov rax, [rdx]
0x180a12217:  mov r12, rdx
0x180a1221a:  mov [rbp-0x28], rax
0x180a1221e:  mov r13, rcx
0x180a12221:  mov rax, [rdx+8]
0x180a12225:  mov [rbp-0x20], rax
...
0x180a12236:  call 0x1809dc3f0
0x180a1224d:  mov ecx, [rip+0x22c4aa9]
0x180a12253:  mov rax, gs:[0x58]
0x180a12261:  mov rax, [rax+rcx*8]
0x180a12265:  mov eax, [rdx+rax]
0x180a12268:  cmp [rip+0x22c4abe], eax
0x180a1226e:  jg 0x180a12668
```

Representative invoke sequence inside the fire body:

```asm
0x180a1248a:  call qword ptr [r9 + 0x18]         ; INVOKE HOLDER CALLBACK
```

### Fire upstream iterator

Fire method VA: `0x180a12200` (subject vtable slot `0xa0`).
Holder stride: `0x28`.

- Function-start candidates (INT3-preceded): **48882**
- Direct E8 callers of fire: **0**
- Indirect `call [reg+0xa0]` sites: **120**
- Unique enclosing fns for all sites: **97**
- Iterator candidates: **4**
- Loop sites: **8**

Iterator candidates:

| fn VA | site count | insn count | iter-header detected | stride insns | straddling back-edges |
|---|---|---|---|---|---|
| `0x18100efa0` | 2 | 1135 | no | 4 | 10 |
| `0x181013b90` | 2 | 1180 | yes | 2 | 14 |
| `0x181053780` | 3 | 1236 | no | 12 | 8 |
| `0x18136d8c2` | 3 | 1118 | no | 12 | 2 |

Selected iterator fn: **`0x181053780`**. Anchor fire-call site VA: **`0x1810540aa`**. Insn count: **1236**.

Stride-0x28 holder advance:

| va | reg | insn |
|---|---|---|
| `0x181053a1f` | rbx | `lea rbx, [rax + rax*4]` |
| `0x181053de7` | rcx | `lea rcx, [rax + rax*4]` |
| `0x18105409e` | r15 | `lea r15, [rax + rax*4]` |
| `0x18105493a` | rcx | `lea rcx, [rax + rax*4]` |

Loop back-edges straddling the fire-call site:

| va | target | insn |
|---|---|---|
| `0x18105413b` | `0x181054083` | `jmp 0x181054083` |
| `0x1810541d1` | `0x181053f6d` | `je 0x181053f6d` |
| `0x1810541e7` | `0x181053f6d` | `jmp 0x181053f6d` |

Iterator's single upstream caller: `0x18103564f` (lea_rip) inside enclosing fn `0x181034330` — the notify-fire entry point.

Narrative: when the anti-cheat kernel-side evaluation raises an `ActionRequired` decision for a given handle, control reaches `0x181034330`, which loads the appropriate `Subject` instance (one of the 38 known), and calls the iterator `0x181053780`. The iterator walks `[subject+head .. subject+tail)` at stride 0x28, invoking fire method `0x180a12200` once per holder. The fire method builds the CallbackInfo struct and invokes `holder.user_callback(client_data, &info)` exactly once — that is the 36/38 fan-out origin.

### Invoke sites refilter

Pattern of the TRUE fire-call signature (Stage 76):

```
mov  <r>, qword ptr [rcx]        ; load holder vtable ptr
...                              ; <= 32 bytes, <r> unclobbered
call qword ptr [<r> + 0x18]      ; virtual slot 3 dispatch
```

Counts:

- Raw `call qword ptr [reg+0x18]` sites in exec sections: **1028**
- Stage 34 all_sites_scanned: **1393**
- Stage 34 candidate sites (post-filter): **365**
- Stage 76 two-step pattern hits (TRUE fire sites): **409**
- Overlap with Stage 34 candidates: **44**
- Stage 34 candidates not matching Stage 76 pattern: **321** (false positives — generic C++ virtual-slot-3 calls on arbitrary objects)
- Stage 86 sites not in Stage 34 candidate set: **365**
- Struct builds verified (>=3 CallbackInfo field writes before site): **36**

Vtable-register distribution:

| reg | count |
|---|---|
| `rax` | 394 |
| `r9` | 10 |
| `rdx` | 2 |
| `r8` | 2 |
| `r10` | 1 |

Most common vtable-register: **`rax`**.

Sample fire-site at `0x180a305be` (section `.text`), the primary FIRE fn @ `0x180a305b0`:

- `mov rax, [rcx]` @ `0x180a305b6`
- `call qword ptr [rax+0x18]` @ `0x180a305be`
- CallbackInfo struct-build base: `rsi`
- Fields covered: 0x0, 0x8, 0x10, 0x18

| offset | field | size | write VA | insn |
|---|---|---|---|---|
| 0x0 | ClientData | 8 | `0x180a30526` | `mov [rsi], rax` |
| 0x8 | ClientHandle | 8 | `0x180a3052d` | `mov [rsi + 8], rcx` |
| 0x10 | ClientAction | 8 | `0x180a3053b` | `mov [rsi + 0x10], rax` |
| 0x18 | ActionReasonDetails | 8 | `0x180a3053f` | `mov [rsi + 0x18], rax` |

Second high-confidence fire-site at `0x180a0ff96`:

| offset | field | size | write VA |
|---|---|---|---|
| 0x0 | ClientData | 8 | `0x180a0feaa` |
| 0x8 | ClientHandle | 4 | `0x180a0feb4` |
| 0x10 | ClientAction | 8 | `0x180a0fecb` |
| 0x18 | ActionReasonDetails | 4 | `0x180a0fed6` |

---

## OnAction

### OnAction callback

Holder vtable pinned at `0x181bb55e8` (section `.rdata`). Readers of callback-holder vtable: **51 sites** — construction / vtable-install points where the SDK dispatches into user-registered OnClientActionRequired callbacks.

Holder vtable slot table (first 32 slots):

| idx | offset | slot_va | fn_va | head_mnem | stub? |
|---|---|---|---|---|---|
| 0 | 0x0 | `0x181bb55e8` | `0x181a6e1a8` | jmp | Y |
| 1 | 0x8 | `0x181bb55f0` | `0x180a28d00` | lea | N |
| 2 | 0x10 | `0x181bb55f8` | `0x180a28eb0` | push | N |
| 3 | 0x18 | `0x181bb5600` | `0x180a2b620` | mov | N |
| 4 | 0x20 | `0x181bb5608` | `0x181a6e1a8` | jmp | Y |
| 5 | 0x28 | `0x181bb5610` | `0x180a2d1b0` | lea | N |
| 6 | 0x30 | `0x181bb5618` | `0x180a28eb0` | push | N |
| 7 | 0x38 | `0x181bb5620` | `0x180a35b20` | mov | N |
| 8 | 0x40 | `0x181bb5628` | `0x180a35fb8` | movsxd | N |
| 9 | 0x48 | `0x181bb5630` | `0x180a35f4c` | movsxd | N |
| 10 | 0x50 | `0x181bb5638` | `0x180a35ecc` | movsxd | N |
| 11 | 0x58 | `0x181bb5640` | `0x180a35d7c` | movsxd | N |
| 12 | 0x60 | `0x181bb5648` | `0x180a35fe4` | movsxd | N |
| 13 | 0x68 | `0x181bb5650` | `0x180a35fd8` | movsxd | N |
| 14 | 0x70 | `0x181bb5658` | `0x180a35c24` | movsxd | N |
| 15 | 0x78 | `0x181bb5660` | `0x180a35c24` | movsxd | N |
| 16 | 0x80 | `0x181bb5668` | `0x180a35c80` | movsxd | N |
| 17 | 0x88 | `0x181bb5670` | `0x1809db1d0` | ret | N |
| 18 | 0x90 | `0x181bb5678` | `0x1809db1d0` | ret | N |
| 19 | 0x98 | `0x181bb5680` | `0x1809db9b0` | mov | N |
| 20 | 0xa0 | `0x181bb5688` | `0x1809dc520` | push | N |
| 21 | 0xa8 | `0x181bb5690` | `0x1809db9b0` | mov | N |
| 22 | 0xb0 | `0x181bb5698` | `0x180a16370` | mov | N |
| 23 | 0xb8 | `0x181bb56a0` | `0x180a28d10` | add | N |
| 24 | 0xc0 | `0x181bb56a8` | `0x1809dbeb0` | push | N |
| 25 | 0xc8 | `0x181bb56b0` | `0x180a291a0` | add | N |
| 26 | 0xd0 | `0x181bb56b8` | `0x1809dbeb0` | push | N |
| 27 | 0xd8 | `0x181bb56c0` | `0x181a6e1a8` | jmp | Y |
| 28 | 0xe0 | `0x181bb56c8` | `0x180a2d1b0` | lea | N |
| 29 | 0xe8 | `0x181bb56d0` | `0x180a305b0` | push | N |
| 30 | 0xf0 | `0x181bb56d8` | `0x180a30a10` | mov | N |
| 31 | 0xf8 | `0x181bb56e0` | `0x180a28bb0` | jmp | N |

Slot 2 (offset +0x10) @ `0x180a28eb0` — the FORWARDER / INVOKE slot:

```asm
0x180a28eb0:  push    rbx
0x180a28eb2:  sub     rsp, 0x20
0x180a28eb6:  mov     rax, [rcx]
0x180a28eb9:  xor     edx, edx
0x180a28ebb:  mov     rbx, rcx
0x180a28ebe:  call    qword ptr [rax + 0x18]       ; INVOKE -> [holder+0x18]
0x180a28ec1:  mov     rcx, [rip + 0x2318ca0]
0x180a28ec8:  mov     rdx, rbx
0x180a28ecb:  mov     rax, [rcx]
0x180a28ece:  add     rsp, 0x20
0x180a28ed2:  pop     rbx
0x180a28ed3:  jmp     qword ptr [rax + 0x30]
```

### OnAction final invoke

Public SDK CallbackInfo struct:

```c
struct EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo {
    void* ClientData;                         // +0x00
    void* ClientHandle;                       // +0x08 (opaque)
    int   ClientAction;                       // +0x10 (2-value enum)
    int   ActionReasonCode;                   // +0x14 (11-value enum)
    const char* ActionReasonDetailsString;    // +0x18
};  // sizeof = 0x20, strictly 8-byte aligned
```

Counts:

- Direct `call [reg+0x18]` sites scanned: **1379**
- `mov rax,[reg+0x18]; call rax` sites scanned: **14**
- Candidate OnAction invoke sites (struct-build score >= 2): **365**

Top candidates (first 10):

| # | site VA | reg | enclosing fn | callers | build score | writes matched |
|---|---|---|---|---|---|---|
| 1 | `0x180a305be` | rax | `0x180a305b0` | 0 | 3 | 1/5 |
| 2 | `0x180ae4bd4` | rax | `0x180ae4b80` | 0 | 2 | 1/5 |
| 3 | `0x180af34a1` | rax | `0x180af2ab0` | 0 | 2 | 2/5 |
| 4 | `0x180af5f5a` | rax | `0x180af5e0c` | 0 | 3 | 1/5 |
| 5 | `0x180b80f41` | rax | `0x180b8089e` | 0 | 3 | 1/5 |
| 6 | `0x180b890a1` | rax | `0x180b88ce9` | 0 | 3 | 1/5 |
| 7 | `0x180b89b61` | rax | `0x180b89723` | 0 | 3 | 1/5 |
| 8 | `0x180b8a566` | rax | `0x180b8a138` | 0 | 3 | 1/5 |
| 9 | `0x180bc8d58` | rax | `0x180bc8d0d` | 0 | 2 | 1/5 |
| 10 | `0x180be9055` | rax | `0x180be9037` | 0 | 2 | 1/5 |

High-confidence builder with 4/5 fields written:

- `0x180c58450` / `0x180c584ab` — enc fn `0x180c583c3`, build score 6, writes 4/5

### OnAction holder fanout

Classification summary (holder-vtable readers at `0x181bb55e8`):

| class | count |
|---|---|
| CONSTRUCTOR | 51 |
| DISPATCHER | 0 |
| DEBUG | 0 |
| OTHER | 0 |

All 51 reader sites are CONSTRUCTOR sites (write the vtable pointer into a holder instance). The actual notify-fire path dereferences `[holder+0]` dynamically — not the global immediate — so its call sites can't be pinned by immediate-scan alone.

Interpretation of holder vtable slot semantics:
- `OFFSET_THUNK` — `lea rax, [rcx+N]; ret` (interface-pointer / multi-inheritance adjustor)
- `RTTI_THUNK` — `jmp qword ptr [rip+disp]` style import thunk (type_info / vftable metadata)
- `FORWARDER` — `mov rax, [rcx]; call [rax+K]` (forwards back through vtable slot K)
- `DESTRUCT` — refcount at `[obj+0xc]`, rewrites `[obj]` vtable, jumps to arena-free
- `INVOKE` — dereferences `[this+0x18]` (user callback) and tail-calls it

Per-site reader VAs (51 total):
`0x180a2894f, 0x180a289cf, 0x180acfc8a, 0x180ad35b4, 0x180b214bf, 0x180b2184f, 0x180c1dcdf, 0x180c1dfdf, 0x180f9bbbf, 0x180fb80df, 0x180fb817f, 0x180fb821f, 0x180fb82af, 0x180fb834f, 0x180fec0c0, 0x180feccbb, 0x180fed92b, 0x180feed4a, 0x180ff0227, 0x181016b2c, 0x181016bd2, 0x181016d3d, 0x18106534f, 0x18106598f, 0x181099649, 0x18109a258, 0x1810fba73, 0x1810fd55f, 0x1810fd7ef, 0x1811021c8, 0x18115f93f, 0x1811f257f, 0x1812d6c12, 0x1812d6e4f, 0x1813b1b9f, 0x1813b249f, 0x1813e0837, 0x18140dc86, 0x18143a711, 0x18143ead0, 0x18149257f, 0x1814a4c20, 0x1814a4d70, 0x1814a4eb7, 0x1814a6e28, 0x18155a0e4, 0x1815de44a, 0x1815f73bf, 0x1815f77df, 0x1815f787f, 0x18166579f`

Constructor chain 1 example — site `0x180a2894f`:
- vtable store: `mov [r8+0x0], rax` @ `0x180a28955`
- enclosing fn: `0x180a28920`
- allocation preceding store: `0x180a28945` -> `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- vtable-slot xref in `.rdata`: `0x181bb4b90` (the final concrete-class vtable)

Constructor chain 2 example — site `0x180a289cf`:
- vtable store: `mov [r8+0x0], rax` @ `0x180a289d5`
- enclosing fn: `0x180a289a0`
- allocation: `0x180a289c5` -> `EOSSDK_Alloc_Interface[0x10]@0x182d41b68`
- vtable-slot xref: `0x181bb58c0`

---

## AntiCheat server vtable (semantic + method names)

AntiCheatServer impl-class vtable (Stage 61-constant pinned at `0x181bb4930`, 128 slots at `0x0..0x3f8`). Server sub-object vtable lives at `0x181bb4b80` = impl + `0x250`.

Structural layout:
- `0x0 .. 0x248` (74 slots): primary-base impl-class methods
- `0x250 .. 0x3f8` (54 slots): AntiCheatServer interface sub-object (28 public methods + padding)

The interface is a secondary C++ base. Each public export's thunk does `mov rcx,[rcx]; mov rax,[rcx]; call [rax+N]` where N is slot offset within the sub-object vtable. N + `0x250` gives slot's offset in the impl-class table.

### Server exports -> impl-class vtable slot mapping

| export | sub_off | impl_off | impl_slot_va | func_va | category |
|---|---|---|---|---|---|
| AddNotifyMessageToClient | 0x0 | 0x250 | `0x181bb4b80` | `0x180a1de30` | notify |
| **AddNotifyClientActionRequired** | **0x10** | **0x260** | **`0x181bb4b90`** | **`0x180a28920`** | **notify** |
| RemoveNotifyClientActionRequired | 0x18 | 0x268 | `0x181bb4b98` | `0x180a28d00` | notify |
| AddNotifyClientAuthStatusChanged | 0x20 | 0x270 | `0x181bb4ba0` | `0x180a28eb0` | notify |
| RemoveNotifyClientAuthStatusChanged | 0x28 | 0x278 | `0x181bb4ba8` | `0x180a2b620` | notify |
| BeginSession | 0x30 | 0x280 | `0x181bb4bb0` | `0x181a6e1a8` | session (stubbed) |
| EndSession | 0x38 | 0x288 | `0x181bb4bb8` | `0x181a6e1a8` | session (stubbed) |
| RegisterClient | 0x40 | 0x290 | `0x181bb4bc0` | `0x180a305b0` | client |
| UnregisterClient | 0x48 | 0x298 | `0x181bb4bc8` | `0x180a30a80` | client |
| ReceiveMessageFromClient | 0x50 | 0x2a0 | `0x181bb4bd0` | `0x180a1c580` | receive |
| SetClientDetails | 0x58 | 0x2a8 | `0x181bb4bd8` | `0x181a6e1a8` | client (stubbed) |
| SetGameSessionId | 0x60 | 0x2b0 | `0x181bb4be0` | `0x181a6e1a8` | session (stubbed) |
| SetClientNetworkState | 0x68 | 0x2b8 | `0x181bb4be8` | `0x181a6e1a8` | client (stubbed) |
| GetProtectMessageOutputLength | 0x70 | 0x2c0 | `0x181bb4bf0` | `0x181a6e1a8` | unprotect (stubbed) |
| ProtectMessage | 0x78 | 0x2c8 | `0x181bb4bf8` | `0x1809dbf80` | unprotect |
| UnprotectMessage | 0x80 | 0x2d0 | `0x181bb4c00` | `0x181a6e1a8` | unprotect (stubbed) |
| RegisterEvent | 0x88 | 0x2d8 | `0x181bb4c08` | `0x180a19110` | register-event |
| LogEvent | 0x90 | 0x2e0 | `0x181bb4c10` | `0x181a6e1a8` | log (stubbed) |
| LogGameRoundStart | 0x98 | 0x2e8 | `0x181bb4c18` | `0x181a6e1a8` | log (stubbed) |
| LogGameRoundEnd | 0xa0 | 0x2f0 | `0x181bb4c20` | `0x181a6e1a8` | log (stubbed) |
| LogPlayerSpawn | 0xa8 | 0x2f8 | `0x181bb4c28` | `0x181a6e1a8` | log (stubbed) |
| LogPlayerDespawn | 0xb0 | 0x300 | `0x181bb4c30` | `0x1809dbeb0` | log (scalar-dtor) |
| LogPlayerRevive | 0xb8 | 0x308 | `0x181bb4c38` | `0x640025` | log (invalid) |
| LogPlayerTick | 0xc0 | 0x310 | `0x181bb4c40` | `0x0` | log (null) |
| LogPlayerUseWeapon | 0xc8 | 0x318 | `0x181bb4c48` | `0x180a28c70` | log (refcount release) |
| LogPlayerUseAbility | 0xd0 | 0x320 | `0x181bb4c50` | `0x1809dbeb0` | log (scalar-dtor) |
| LogPlayerTakeDamage | 0xd8 | 0x328 | `0x181bb4c58` | `0x180a28ab0` | log (callback-holder copy template) |

### Groupings

**session slots (3):** 0x280 BeginSession, 0x288 EndSession, 0x2b0 SetGameSessionId
**client slots (4):** 0x290 RegisterClient, 0x298 UnregisterClient, 0x2a8 SetClientDetails, 0x2b8 SetClientNetworkState
**notify slots (5):** 0x250 AddNotifyMessageToClient, 0x260 AddNotifyClientActionRequired, 0x268 Remove(ClientActionRequired), 0x270 AddNotifyClientAuthStatusChanged, 0x278 Remove(ClientAuthStatusChanged)
**log slots (10):** 0x2e0 LogEvent, 0x2e8 LogGameRoundStart, 0x2f0 LogGameRoundEnd, 0x2f8 LogPlayerSpawn, 0x300 LogPlayerDespawn, 0x308 LogPlayerRevive, 0x310 LogPlayerTick, 0x318 LogPlayerUseWeapon, 0x320 LogPlayerUseAbility, 0x328 LogPlayerTakeDamage
**unprotect slots (3):** 0x2c0 GetProtectMessageOutputLength, 0x2c8 ProtectMessage, 0x2d0 UnprotectMessage
**receive slots (1):** 0x2a0 ReceiveMessageFromClient
**register-event slots (1):** 0x2d8 RegisterEvent

### Semantic category histogram

| category | n |
|---|---|
| trivial | 28 |
| sub-object-tail | 27 |
| impl-prim | 16 |
| impl-session | 11 |
| log | 10 |
| refcount | 9 |
| shared-stub | 7 |
| notify | 5 |
| client | 4 |
| session | 3 |
| unprotect | 3 |
| impl-data | 2 |
| impl-composite | 1 |
| receive | 1 |
| register-event | 1 |

### Server sub-object vtable at `0x181bb4b80`

First 32 slots (abbreviated):

| idx | off | slot_va | func_va | server API |
|---|---|---|---|---|
| 0 | 0x0 | `0x181bb4b80` | `0x180a1de30` | AddNotifyMessageToClient / RemoveNotifyMessageToClient |
| 1 | 0x8 | `0x181bb4b88` | `0x1809db1d0` | (bare ret stub) |
| 2 | 0x10 | `0x181bb4b90` | `0x180a28920` | **AddNotifyClientActionRequired** |
| 3 | 0x18 | `0x181bb4b98` | `0x180a28d00` | RemoveNotifyClientActionRequired |
| 4 | 0x20 | `0x181bb4ba0` | `0x180a28eb0` | AddNotifyClientAuthStatusChanged |
| 5 | 0x28 | `0x181bb4ba8` | `0x180a2b620` | RemoveNotifyClientAuthStatusChanged |
| 6 | 0x30 | `0x181bb4bb0` | `0x181a6e1a8` | BeginSession (purecall) |
| 7 | 0x38 | `0x181bb4bb8` | `0x181a6e1a8` | EndSession (purecall) |
| 8 | 0x40 | `0x181bb4bc0` | `0x180a305b0` | RegisterClient |
| 9 | 0x48 | `0x181bb4bc8` | `0x180a30a80` | UnregisterClient |
| 10 | 0x50 | `0x181bb4bd0` | `0x180a1c580` | ReceiveMessageFromClient |
| 11 | 0x58 | `0x181bb4bd8` | `0x181a6e1a8` | SetClientDetails (purecall) |
| 12 | 0x60 | `0x181bb4be0` | `0x181a6e1a8` | SetGameSessionId (purecall) |
| 13 | 0x68 | `0x181bb4be8` | `0x181a6e1a8` | SetClientNetworkState (purecall) |
| 14 | 0x70 | `0x181bb4bf0` | `0x181a6e1a8` | GetProtectMessageOutputLength (purecall) |
| 15 | 0x78 | `0x181bb4bf8` | `0x1809dbf80` | ProtectMessage |
| 16 | 0x80 | `0x181bb4c00` | `0x181a6e1a8` | UnprotectMessage (purecall) |
| 17 | 0x88 | `0x181bb4c08` | `0x180a19110` | RegisterEvent |
| 18-21 | 0x90..0xa8 | | `0x181a6e1a8` | Log* (purecall) |
| 22 | 0xb0 | `0x181bb4c30` | `0x1809dbeb0` | LogPlayerDespawn |
| 23 | 0xb8 | `0x181bb4c38` | `0x640025` | LogPlayerRevive (invalid) |
| 24 | 0xc0 | `0x181bb4c40` | `0x0` | LogPlayerTick (null) |
| 25 | 0xc8 | `0x181bb4c48` | `0x180a28c70` | LogPlayerUseWeapon |
| 26 | 0xd0 | `0x181bb4c50` | `0x1809dbeb0` | LogPlayerUseAbility |
| 27 | 0xd8 | `0x181bb4c58` | `0x180a28ab0` | LogPlayerTakeDamage |

AddNotifyClientActionRequired callback plumbing (slot +0x10):

| field | value |
|---|---|
| allocated holder size | 0x28 bytes |
| notify-manager global (singleton) | `0x182d41b68` (`.data`) |
| callback-holder vtable | `0x181bb55e8` (`.rdata`) |

Reader count for notify-manager singleton `0x182d41b68`: **54,395**.

---

## AntiCheat internals cracked (how the Fortnite side talks to EAC)

### Message task types (CC* codes)

Server-side anti-cheat uses abbreviations in log strings:
- **CCKE** — likely "Client Challenge Key Exchange"
- **CCKET** — "Client Challenge Key Exchange Timeout"
- **CCRT** — "Client Challenge Response Timeout" (remote auth)
- **CCTT** — "Client Connection Trust Timeout"

### Internal result codes observed in `[ReceiveMessageFromClient]` paths

- `Corrupted data received and discarded`
- `Message too large`
- `Internal data corruption`
- **`Internal token mismatch`** — cryptographic token validation failed
- `Packet flow mismatch` — sequence/ordering check failed
- `Client Integrity Violation` — the cheat-detection path
- `NullClient` — null-client mode (bypass)
- `Unexpected result code`

### Session modes

`[BeginSession-%03i] Mode: %i` — multiple session modes; server-side has `bEnableGameplayData: %i` flag.

### Authentication flow (inferred)

**Client:**
```
BeginSession(LocalUserId, AccessToken, PlatformUserId)
  -> requires Connect login first ("Invalid LocalUserId. Verify that an
    EOS Connect login session is active and has not expired.")
```

**Server:**
```
BeginSession(ServerName, RegisterTimeout, bEnableGameplayData)
  -> called from single thread (enforced)
  -> RegisterClient(ClientHandle, ClientType, ClientPlatform, AccountId_...)
    -> each client gets its own CCRT (challenge-response) timeout
  -> SetClientDetails + SetClientNetworkState + SetGameSessionId
```

**Peer (P2P mode):**
```
RegisterPeer(Handle, ClientType, ClientPlatform, AuthenticationT...)
  -> "Token validation failed for peer: %p"
  -> "Discarded data from peer: %p"
  -> "Queuing kick event for peer: %p, reason: %i"
```

### Enforcement actions

- **Kick:** `[QueuePeerKickEvent] Queuing kick for peer: %p, reason: %i`
- **Temporary ban with expiration:**
  - `[ApplyLocalTemporaryBan] AccountId: %s has been temporarily banned, ban expires in %s`
  - `[ApplyLocalTemporaryBan] AccountId: %s has had their temporary ban extended, ban ex...`
- **Action required callback (to game):** `[ClientActionRequired] Client: %p Action: %i ActionReason: %i Details: %s`

### Backend communication

- `Backend message request completed`
- `Backend responded with ServiceUnavailable. Waiting %u ms (%f seconds) before query...`
- `Backend responded with unexpected error`
- `Received backend info message: %s`
- `QueryServiceStatus backend API called too many times, throttling.`
- `SendClientMessage backend API called too many times, throttling.`

### Service availability status

- `Service status updated. PreviousKicksEnabledValue: %i NewKicksEnabledValue: %i`
- `Anti-cheat service disabled on backend.`
- `Deferring client action due to service or backend status.`

This is the **backend kill switch** — Epic can disable kicks server-side.

### Thread-safety enforcement

Error paths:
- `EOS_AntiCheatServer_BeginSession called from unknown thread. One thread must be used to interact with all...`
- Same for `EndSession`, `RegisterClient`, `UnregisterClient`, `ReceiveMessageFromClient`, `SetClientDetails`, `SetGameSessionId`, `SetClientNetworkState`

**All anti-cheat API calls must come from a single dedicated thread.** This is enforced client-side AND server-side via thread-id check on every call.

### Null-client fallback paths in EOSSDK

- `Anti-cheat client not available, using null client`
- `Anti-cheat client not available. Verify that the game was started using the anti-ch...` (truncated at "anti-cheat launcher")
- `Anti-cheat client not available. Result code %i (%s).`

EOSSDK itself falls back to null-client if EAC can't initialize.

### Notification system

- Each `AddNotify*` returns a `NotificationId` (u64)
- `NotificationId=[%llu]` logged on every bind
- `Attempted to remove a handler with an invalid notification id` — error
- `Attempted to remove a handler that was not bound` — error
- `No handler has been bound with AddNotifyMessageToServer` — client must bind message-handler BEFORE `BeginSession`

### PollStatus mechanism

- `PollStatus: Called with NotifyClientIntegrityViolated present, the callback replace...`
- `PollStatus: Cached Violation with Type: %i Message: %s`
- `[PollStatusInternal] Could not enqueue the cached violation`
- `[PollStatusInternal] Client Violation with Type: %i Message: %s, len: %i`
- `The message provided by the client-side exceeded our capacity.`
- `Calling the ClientIntegrityViolated callback with violation information.`

Violations are captured, cached, and delivered via PollStatus OR via the ClientIntegrityViolated callback.

### Export count summary (1,086 exports)

| Category | Count |
|---|---|
| EOS_TextChatClient | 64 |
| EOS_PartiesInternal | 63 |
| EOS_Platform | 57 |
| EOS_AntiCheatClient | 27 |
| EOS_AntiCheatServer | 28 |
| EOS_Lobby | 46 |
| EOS_RTCAudio | 42 |
| EOS_Ecom | 41 |
| EOS_UI | 41 |
| EOS_InventoryItem | 40 |
| EOS_Connect | 39 |
| EOS_Matchmaking | 36 |
| EOS_Sessions | 33 |
| EOS_K3S | 28 |
| EOS_Auth | 23 |
| EOS_CustomInvites | 23 |
| EOS_Audio | 22 |
| EOS_Achievements | 21 |
| EOS_GameClips | 21 |
| EOS_Presence | 21 |
| EOS_RTCAudioModeration | 21 |

### Fortnite + EAC integration model (byte-verified)

```
Game startup
  FortniteClient-Win64-Shipping_EAC_EOS.exe (launcher)
     Loads EasyAntiCheat_EOS_Setup.exe (installs service if needed)
     Downloads EAC modules from modules-cdn.eac-prod.epicgames.com
     Verifies module signatures via OpenSSL CMS
     Acquires EasyAntiCheatLauncherSemaphore
     Launches FortniteClient-Win64-Shipping.exe
        TLS callback @ 0x15e4f4800 unpacks game code
          (builds API names on stack byte-by-byte)
        Game code:
           Loads EOSSDK-Win64-Shipping.dll (this binary)
           EOS_Platform_GetAntiCheatClientInterface
           Binds notification handlers:
              MessageToServer
              MessageToPeer
              PeerActionRequired
              PeerAuthStatusChanged
              ClientIntegrityViolated  <- CHEAT CALLBACK
           EOS_AntiCheatClient_BeginSession(LocalUserId, AccessToken)
           For each outbound network message:
              ProtectMessage -> wrap in EAC envelope
           For each inbound:
              UnprotectMessage -> unwrap/verify
           Every tick: PollStatus
           If violation detected -> ClientIntegrityViolated
             fires -> game responds (log out, show message)

Server side (dedicated server or peer-to-peer)
  EOS_Platform_GetAntiCheatServerInterface
  BeginSession(ServerName, RegisterTimeout, bEnableGameplayData)
  For each connecting player:
     RegisterClient(ClientHandle, ClientType, Platform, AccountId)
     SetClientDetails + SetClientNetworkState
     (Challenge-response auth via CCKE/CCRT tasks)
  Every game tick/event:
     LogPlayerTick(...)
     LogPlayerUseWeapon(...)
     LogPlayerUseAbility(...)
     LogPlayerTakeDamage(...)
     LogPlayerSpawn / LogPlayerDespawn
  If backend decides player cheated:
     NotifyClientActionRequired(Client, Action=kick/ban,
       ActionReason, Details) fires
```

---

## AntiCheat real fire hunt

Fire method VA: `0x180a12200` (subject vtable slot `0xa0`). AntiCheatServer impl vtable: `0x181bb4930`. AntiCheatServer sub-object vtable: `0x181bb4b80`. AntiCheat holder vtable: `0x181bb55e8`.

Scan counters:
- Candidate fns scanned: **97**
- Event-string refs: 0
- Vtable refs (AntiCheat*): 3
- Notify-slot indirect calls: **150**
- Action-enum immediates: **160**
- Iterator-pattern fns (stride-0x28 + holder+0x18 + fire): **4**
- Candidate trampolines (score >= 1): **33**
- Full-chain trampolines (score >= 2 + iterator pattern): **4**

Highest-confidence trampoline: **`0x18100efa0`** (score 15, iterator pattern: yes).

- Fire-call sites inside fn: 2 — `0x18100f68d`, `0x18100f6a2` (`call qword ptr [reg+0xa0]`)
- Stride-0x28 holder-advance LEAs: 1 at `0x18100f633`: `lea reg, [rax + rax*4]` (* 8 = 0x28)
- `[holder+0x18]` user-callback loads: 2 at `0x18100f795`, `0x18100fe7a`
- AntiCheat notify-slot indirect calls: 3 — `0x18100fa38`, `0x18100fbfb`, `0x18101004d` -> slot 0x10 (AddNotifyClientActionRequired)

Chain narrative:

```
AntiCheat kernel-side evaluation decides `ActionRequired` on a client
        |
        v (E8 rel32 call, see direct_callers)
Trampoline  0x18100efa0
   | loads Subject* for the AntiCheat notify-event, iterates
   | holder list at stride 0x28, loading holder->user_callback at
   | +0x18, calling the fire method via vtable slot 0xa0:
        v
Fire method 0x180a12200  (subject vtable slot 0xa0)
   | builds CallbackInfo, calls holder->user_callback(client_data,
   | &CallbackInfo) exactly once per holder
        v
user ClientActionRequired / PeerActionRequired / ClientIntegrityViolated
callback registered via AddNotify*
```

Top AntiCheat vtable xref match: `0x181016520` (score 23) — AntiCheat_holder xrefs at `0x181016b2b`, `0x181016bd1`, `0x181016d3c`.

Callers of top candidates (direct E8 + .rdata qword + .text LEA):

- `0x181016520` (score 23): 1 direct E8 caller at `0x1810162a2`
- `0x18100efa0` (score 15): no direct E8 callers, 1 `.rdata` qword ref at `0x181c7a410`
- `0x181013b90` (score 15): no direct E8 callers, 1 `.rdata` qword ref at `0x181c7a428`
- `0x18186cbc0` (score 15): no direct E8 callers, 1 `.rdata` qword ref at `0x182b6c558`
- `0x181034330` (score 11): **18 direct E8 callers** (the 18-trampoline set above)

---

## AntiCheat common types

Scanned 34,504 strings. Summary:

- Action-enum cmp (imm=1) sites near `[ClientActionRequired]` xref: **70**
- ActionReason-enum cmp (imm=9/10/11) sites near anchor: **1**
- Standalone enum-value name strings (Invalid/HeartbeatTimeout/...): **3**
- Struct initializers (shape match): **2**
- 'AntiCheatCommon' mangled/string hits: **10**
- 'Common' vtable-name candidates: **0** (RTTI stripped in MSVC Shipping build)

### `AntiCheatCommon` string table hits (10)

| VA | text |
|---|---|
| `0x181bbe300` | Invalid parameter EOS_AntiCheatCommon_RegisterEventOptions.EventId reason: must be >= EOS_ANTICHEATCOMMON_REGISTEREVENT_CUSTOMEVENTBASE |
| `0x181bbe410` | Invalid parameter EOS_AntiCheatCommon_RegisterEventOptions.EventName reason: must not be empty or null |
| `0x181bbe4e0` | Invalid parameter EOS_AntiCheatCommon_RegisterEventOptions.EventName reason: must contain only characters 0-9, A-Z, a-z, '_', '-' |
| `0x181bbe5f0` | Invalid parameter range EOS_AntiCheatCommon_RegisterEventOptions.ParamDefsCount (%d), expected (%d) to (%d) |
| `0x181bbe6d0` | Invalid parameter EOS_AntiCheatCommon_RegisterEventOptions.ParamDefs[i].ParamName reason: must not be empty or null |
| `0x181bbe7c0` | Invalid parameter EOS_AntiCheatCommon_RegisterEventOptions.ParamDefs[i].ParamName reason: must contain only characters 0-9, A-Z, a-z, '_', '-' |
| `0x181bbe8e0` | Invalid parameter EOS_AntiCheatCommon_RegisterEventOptions.ParamDefs[i].ParamType reason: must not be EOS_ACCEPT_Invalid |
| `0x181bbeb80` | Invalid parameter EOS_AntiCheatCommon_LogEventOptions.Params reason: must not be null |
| `0x181bbec30` | Invalid parameter EOS_AntiCheatCommon_LogEventOptions.ParamsCount reason: must be > 0 |
| `0x181bc6410` | Invalid parameter EOS_AntiCheatCommon_SetClientDetailsOptions.ClientHandle reason: cannot be zero |

### Standalone enum-value name strings

| VA | name |
|---|---|
| `0x181be80d0` | Invalid |
| `0x181bed040` | HeartbeatTimeout |
| `0x181bed068` | InternalError |

### `[ClientActionRequired]` format-string anchors

- `0x181bc81a0`: `[AntiCheatServer] [ClientActionRequired] Deferring client action due to service or backend status. Client: %p Action: %i ActionReason: %i Details: %s`
- `0x181bc82d0`: `[AntiCheatServer] [ClientActionRequired] Client: %p Action: %i ActionReason: %i Details: %s`
- `0x181bc8690`: `[AntiCheatServer] [ClientActionRequired] Delivering previously deferred action. Client: %p Action: %i ActionReason: %i Details: %s`

Code xrefs to those format strings:
- code `0x180a58c39` -> str `0x181bc81a0`
- code `0x180a58c99` -> str `0x181bc82d0`
- code `0x180a5abc9` -> str `0x181bc8690`

### Action-enum cmp bound sites (imm=1 within ±0x1000 of anchor): 70 sites

Sample within fire path near `0x180a58c39`: `cmp eax, 0x1` at `0x180a57c43`, `0x180a57c5d`, `0x180a57e5a`, `0x180a57e6f`, `cmp r14d, 0x1` at `0x180a57eb6`, `cmp r15d, 0x1` at `0x180a584ab`, `cmp r13d, 0x1` at `0x180a5a6e6`, `cmp ebx, 0x1` at `0x180a5b249`, `cmp edi, 0x1` at `0x180a5b75e`.

### ActionReason-enum cmp bound sites (imm=9/10/11 within ±0x2000 of anchor): 1

| VA | insn | imm | anchor xref |
|---|---|---|---|
| `0x180a5a920` | `cmp edx, 0xa` | 10 | `0x180a58c39` |

### Struct initializers (OnClientActionRequiredCallbackInfo shape: +0x00, +0x08, +0x10, +0x14, +0x18): 2

| anchor VA | first-store VA | matched disps |
|---|---|---|
| `0x180a58c39` | `0x180a5860f` | 0x0, 0x8, 0x10, 0x14 |
| `0x180a58c99` | `0x180a5860f` | 0x0, 0x8, 0x10, 0x14 |

Notes on enum shape: Action enum has only 2 values (Invalid=0, RemovePlayer=1), so the validator / switch bound is a `cmp eax, 1` or `cmp eax, 2` just before dispatch. ActionReason enum has ~11 values; `%i` formatted — runtime value is opaque to the server side. The type enum for violations corresponds to the documented `EOS_EAntiCheatCommonClientViolationType` enum which includes: Invalid, IntegrityCatalogNotFound, IntegrityCatalogError, IntegrityCatalogCertificateRevoked, IntegrityCatalogMissingMainModule, CorruptedNetworkMessageFlow, etc.

---

## Log impl

Server interface vtable: `0x181bb4b80`. Impl-class vtable: `0x181bb4930`. Purecall thunk: `0x181a6e1a8` (`VCRUNTIME140!_purecall`).

### Vtable slot resolution

| method | server_off | impl_off | slot_va | impl_va | status |
|---|---|---|---|---|---|
| LogEvent | 0x90 | 0x2e0 | `0x181bb4c10` | `0x181a6e1a8` | stubbed (purecall) |
| LogGameRoundStart | 0x98 | 0x2e8 | `0x181bb4c18` | `0x181a6e1a8` | stubbed (purecall) |
| LogGameRoundEnd | 0xa0 | 0x2f0 | `0x181bb4c20` | `0x181a6e1a8` | stubbed (purecall) |
| LogPlayerSpawn | 0xa8 | 0x2f8 | `0x181bb4c28` | `0x181a6e1a8` | stubbed (purecall) |
| LogPlayerDespawn | 0xb0 | 0x300 | `0x181bb4c30` | `0x1809dbeb0` | stubbed-as-dtor (scalar deleting destructor placeholder) |
| LogPlayerRevive | 0xb8 | 0x308 | `0x181bb4c38` | `0x640025` | invalid (read error / holes in vtable) |
| LogPlayerTick | 0xc0 | 0x310 | `0x181bb4c40` | `0x0` | invalid (read error / holes in vtable) |
| LogPlayerUseWeapon | 0xc8 | 0x318 | `0x181bb4c48` | `0x180a28c70` | stubbed-as-release (refcount release helper placeholder) |
| LogPlayerUseAbility | 0xd0 | 0x320 | `0x181bb4c50` | `0x1809dbeb0` | stubbed-as-dtor (scalar deleting destructor placeholder) |
| LogPlayerTakeDamage | 0xd8 | 0x328 | `0x181bb4c58` | `0x180a28ab0` | stubbed-as-holder (callback-holder copy / vtable-install template) |

Total log slots: **10**. Really implemented (non-stub body): **0**. Stubbed (purecall or dtor/release placeholder or unreadable): **8**.

On this Fortnite *client* build, the AntiCheatServer vtable at `0x181bb4b80` is only populated for the subset of the interface that the client-side SDK actually needs. `LogEvent`/`LogGameRoundStart`/`LogGameRoundEnd`/`LogPlayerSpawn` slots are explicitly bound to `_purecall`. Slots beyond `LogPlayerSpawn` (`0xa8`) alias into adjacent destructor/release-helper vtables in `.rdata`, so when the `EOS_AntiCheatServer_LogPlayer{Despawn,Revive,Tick,UseWeapon,UseAbility,TakeDamage}` export thunks fetch `[rax+slot]`, they land on destructor-template functions rather than real log implementations. The net effect is identical to a purecall stub: the call is a no-op or crash on a client build.

### LogPlayerDespawn body @ `0x1809dbeb0` (scalar_dtor):

```asm
0x1809dbeb0: push     rbx
0x1809dbeb2: sub      rsp, 0x20
0x1809dbeb6: lea      rax, [rip + 0x11d8d6b]
0x1809dbebd: mov      rbx, rcx
0x1809dbec0: mov      [rcx], rax
0x1809dbec3: test     dl, 1
0x1809dbec6: je       0x1809dbed8
0x1809dbec8: mov      rcx, [rip + 0x2365c99]
0x1809dbecf: mov      rdx, rbx
0x1809dbed2: mov      rax, [rcx]
0x1809dbed5: call     [rax + 0x30]
0x1809dbed8: mov      rax, rbx
0x1809dbedb: add      rsp, 0x20
0x1809dbedf: pop      rbx
0x1809dbee0: ret
```

### LogPlayerUseWeapon body @ `0x180a28c70` (refcount_release):

```asm
0x180a28c70: mov      rcx, [rcx + 0x18]
0x180a28c74: test     rcx, rcx
0x180a28c77: je       0x180a28c94
0x180a28c79: mov      eax, 0xffffffff
0x180a28c7e: lock xadd [rcx + 0xc], eax
0x180a28c83: cmp      eax, 1
0x180a28c86: jne      0x180a28c94
0x180a28c88: mov      rax, [rcx]
0x180a28c8b: mov      edx, 1
0x180a28c90: jmp      qword ptr [rax + 8]
0x180a28c94: ret
```

Dedicated-server build would ship real inline `.text` implementations for each of these slots (encryption, event logging, session lifecycle, etc.) — Fortnite client-side binary stubs them.

---

## Relevant file paths

Absolute paths to source files that fed this section:

- `C:\Users\user\Downloads\eac\EOSSDK_38_SUBJECT_SITES.md`
- `C:\Users\user\Downloads\eac\EOSSDK_ADDNOTIFY_FULL_TRACE.md`
- `C:\Users\user\Downloads\eac\EOSSDK_ANTICHEATSERVER_VTABLE_SEMANTIC.md`
- `C:\Users\user\Downloads\eac\EOSSDK_ANTICHEAT_COMMON_TYPES.md`
- `C:\Users\user\Downloads\eac\EOSSDK_ANTICHEAT_INTERNALS_CRACKED.md`
- `C:\Users\user\Downloads\eac\EOSSDK_ANTICHEAT_REAL_FIRE_HUNT.md`
- `C:\Users\user\Downloads\eac\EOSSDK_ANTICHEAT_SERVER_VTABLE.md`
- `C:\Users\user\Downloads\eac\EOSSDK_DELAY_IMPORT_STUB_ANALYSIS.md`
- `C:\Users\user\Downloads\eac\EOSSDK_FIRE_METHOD_CARVE.md`
- `C:\Users\user\Downloads\eac\EOSSDK_FIRE_UPSTREAM_ITERATOR.md`
- `C:\Users\user\Downloads\eac\EOSSDK_INVOKE_SITES_REFILTER.md`
- `C:\Users\user\Downloads\eac\EOSSDK_LOG_IMPL.md`
- `C:\Users\user\Downloads\eac\EOSSDK_NOTIFY_FIRE_18_TRAMPOLINES.md`
- `C:\Users\user\Downloads\eac\EOSSDK_NOTIFY_MANAGER_SINGLETON.md` (10 MB — sampled)
- `C:\Users\user\Downloads\eac\EOSSDK_NOTIFY_VTABLE_FULL.md`
- `C:\Users\user\Downloads\eac\EOSSDK_ONACTION_FINAL_INVOKE.md` (400 KB — sampled)
- `C:\Users\user\Downloads\eac\EOSSDK_ON_ACTION_CALLBACK.md` (sampled)
- `C:\Users\user\Downloads\eac\EOSSDK_ON_ACTION_HOLDER_FANOUT.md`
- `C:\Users\user\Downloads\eac\EOSSDK_REAL_FIRE_DEEP.md` (sampled)
- `C:\Users\user\Downloads\eac\EOSSDK_REAL_NOTIFY_MANAGER.md`
- `C:\Users\user\Downloads\eac\EOSSDK_SECONDARY_NOTIFY_MANAGER.md`
- `C:\Users\user\Downloads\eac\EOSSDK_SUBJECT_CONSTRUCTORS.md`
- `C:\Users\user\Downloads\eac\EOSSDK_SUBJECT_VTABLE_FULL.md`
- `C:\Users\user\Downloads\eac\EOSSDK_TLS_CALLBACKS.md`
- `C:\Users\user\Downloads\eac\EOS_ANTICHEAT_EXPORTS_FULL.md`
- `C:\Users\user\Downloads\eac\EOS_API_NAMES.md`
- `C:\Users\user\Downloads\eac\EOS_PLATFORM_INTERFACE_TREE.md`
- `C:\Users\user\Downloads\eac\FORTNITE_EAC_CERTS_AND_ERRORS_FULL.md`
- `C:\Users\user\Downloads\eac\FORTNITE_EAC_LAUNCHER_ENV_VARS_CRACKED.md`
- `C:\Users\user\Downloads\eac\FORTNITE_EAC_LAUNCHER_INITIAL_ANALYSIS.md`
- `C:\Users\user\Downloads\eac\FORTNITE_EOSSDK_API_COMPLETE.md`
