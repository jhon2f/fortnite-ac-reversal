# Fortnite EAC_EOS launcher — 4 developer env vars discovered

Byte-verified from `FortniteClient-Win64-Shipping_EAC_EOS.exe` strings.

## The 4 anti-cheat env vars

### 1. `EOS_USE_ANTICHEATCLIENTNULL`

When present, launcher uses the **null client** (no-op anti-cheat).
Message string in binary:
> "Debug environment variable (%s) was present, launching with null client.
>  To use the live module, remove the environment variable."

**Effective bypass of client-side anti-cheat** when this env var is set.
Developer feature for testing — matches the cracked override mechanism.

### 2. `EOS_ANTICHEAT_BOOTSTRAPPER_IMMEDIATE_EXIT_ON_ERROR`

When present, launcher exits immediately on error instead of showing
GUI error dialog. Useful for automated testing / CI.

### 3. `EOS_ANTICHEAT_BOOTSTRAPPER_PROMPT_RESPONSE`

Pre-sets the response to any user prompt (bypass interactive dialog).
Examples the launcher handles:
- Module download prompts
- Signature verification failure prompts
- Launch-with-null-client confirmation

### 4. `EOS_ANTICHEAT_BOOTSTRAPPER_RUN_IN_HEADLESS_MODE`

Run without GUI. Enables server-side / headless anti-cheat validation
or command-line-only invocations.

## Supporting evidence (byte-verified strings)

```
  "Launching with null client due to an explicit request."
  "Could not reach the Easy Anti-Cheat CDN, launching with null client,
   result code: %u."
  "Anti-cheat service disabled on backend."
  "Unlocking the launch lock, allowing next game to launch to take place."
  "Loader component initialized."
  "Running under Wine on MacOS"  ← confirms macOS Wine support!
  "Failed to locate the game binary (Wine)"
  "Failed to initialize Wine helper buffer"
```

## Mangled C++ namespaces (from binary RTTI)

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
  void InitializeAntiCheat(...);  // Windows-specific
};
```

## EAC SDK enums (from binary type-info)

Three enum types used as callback returns:

```cpp
enum EAC_ModuleDownloadProgressResult { ... };  // Called with (downloaded_bytes, total_bytes)
enum EAC_ProtectedGameLaunchResult    { ... };  // Called with error-message string
enum EAC_PromptResponse               { ... };  // Called with 2 strings + response ID
```

## Statically linked libraries confirmed

- **SDL2** (massive — 180+ SDL_ strings including input events, controller mapping, pixel formats)
- **libcurl** (CURL_SSL_BACKEND, CURL_SSLVERSION, CURLOPT_SSLVERSION)
- **OpenSSL** (OPENSSL_CONF, siphash, CMS_digest_verify)

## Other interesting findings

### Null client fallback paths (3 distinct conditions)

1. **Debug env var set**: EOS_USE_ANTICHEATCLIENTNULL
2. **CDN unreachable**: "Could not reach the Easy Anti-Cheat CDN, launching with null client"
3. **Explicit request**: "Launching with null client due to an explicit request"

### Backend kill switch

> "Anti-cheat service disabled on backend."

The Epic telemetry backend can signal to disable anti-cheat per deployment.
(Likely used for maintenance / emergency rollbacks.)

### Wine/Linux/macOS

Three platform tags observed:
- `linux_x64_x86` / `linux_x86_x64`
- "Running under Wine on MacOS" (macOS via Wine)
- Windows (default)

### Steam integration

- `SDL_GAMECONTROLLER_ALLOW_STEAM_VIRTUAL_GAMEPAD` — Steam Virtual Gamepad controller support
- Supports Steam Deck path explicitly

## Fortnite deployment URL (byte-verified)

```
https://modules-cdn.eac-prod.on.epicgames.com/modules/
  prod-fn/62a9473a2dca46b29ccf17577fcf42d7/{windows_x64|linux_x64_x86|linux_x86_x64}
```

This is the EAC-prod CDN endpoint that the launcher hits at startup
to download EAC runtime modules specifically for Fortnite.

## Dossier files

- `fortnite_side/FortniteClient-Win64-Shipping_EAC_EOS.exe` (5.2 MB)
- `fortnite_side/DefaultSettings.json`
- `fortnite_side/Settings.json`
