# FortniteClient-Win64-Shipping_EAC_EOS.exe — initial analysis

The Fortnite-side counterpart to EAC's svc.exe. This is the Epic
Bootstrapper that launches the game AND integrates with EAC.

## PE basics (byte-verified)

- Path: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe`
- Size: 5,210,040 bytes (5.2 MB)
- Machine: x86-64 (0x8664) — different from svc.exe (which is I386)
- ImageBase: 0x140000000
- EntryPoint: 0x1402a37c0
- SizeOfImage: 0x502000 (5 MB mapped)

## Section layout

| Section | VA | VSize | RSize | Role |
|---------|-----|-------|-------|------|
| .text | 0x140001000 | 0x2e3d96 (2.97 MB) | 0x2e3e00 | code |
| .rdata | 0x1402e5000 | 0x1b7ef4 (1.72 MB) | 0x1b8000 | read-only data |
| .data | 0x14049d000 | 0x11bd8 (71 KB) | 0x9c00 | mutable data |
| .pdata | 0x1404af000 | 0x26124 (152 KB) | 0x26200 | exception unwind |
| .fptable | 0x1404d6000 | 0x100 | 0x200 | function ptr table |
| .tls | 0x1404d7000 | 9 | 0x200 | TLS storage |
| _RDATA | 0x1404d8000 | 0x1f4 | 0x200 | extra read-only |
| .rsrc | 0x1404d9000 | 0x21d58 (135 KB) | 0x21e00 | resources |
| .reloc | 0x1404fb000 | 0x6e64 (28 KB) | 0x7000 | relocations |

## Imports (411 total across 15 DLLs)

| DLL | Count | Notable |
|-----|-------|---------|
| KERNEL32 | 177 | process/thread/file/memory |
| USER32 | 112 | GUI, windowing (has GUI!) |
| WS2_32 | 25 | Winsock |
| GDI32 | 23 | graphics |
| WINMM | 21 | timers, audio |
| CRYPT32 | 16 | X.509 handling |
| ADVAPI32 | 13 | CryptoAPI + process tokens |
| IMM32 | 9 | Input method (keyboard localization) |
| SETUPAPI | 6 | hardware enumeration |
| SHELL32 | 7 | shell integration |
| ole32 | 5 | COM |
| VERSION | 3 | file version info |
| bcrypt | 1 | BCryptGenRandom |
| OLEAUT32 | 1 | SysFreeString |

## Fortnite-specific configuration

From adjacent `EasyAntiCheat/DefaultSettings.json`:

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

**Fortnite's Epic Online Services DeploymentId: `62a9473a2dca46b29ccf17577fcf42d7`**
**Fortnite ProductId: `prod-fn`**
**Fortnite SandboxId: `fn`**

## EAC module CDN (new discovery)

Two environment-specific CDN endpoints:

- **Production**: `https://modules-cdn.eac-prod.on.epicgames.com/modules/{{productid}}/{{deploymentid}}/{{system}}`
- **Development**: `https://modules-cdn.eac-gamedev.on.epicgames.com/modules/{{productid}}/{{deploymentid}}/{{system}}`

Templates substitute at runtime:
- `{{productid}}` → `prod-fn` (for Fortnite)
- `{{deploymentid}}` → `62a9473a2dca46b29ccf17577fcf42d7`
- `{{system}}` → platform tag (`windows_x64`, `linux_x64_x86`, `linux_x86_x64`)

**Fortnite's production EAC module URL**:
```
https://modules-cdn.eac-prod.on.epicgames.com/modules/prod-fn/62a9473a2dca46b29ccf17577fcf42d7/windows_x64
```

This is where EAC downloads its runtime modules dynamically. Explains
why the installed svc.exe is relatively small — the big logic lives
in modules fetched from this CDN at runtime.

## Wine/Linux support (NEW intel)

The launcher has explicit Wine/Linux support paths:

- `wine_get_host_version` — detects Wine runtime
- `wine_get_version` — Wine version query
- `/tmp/eac_wine_pid_%X` — Linux temp path for PID file
- `"Failed to locate the game binary (Wine)"` — error path
- `"Failed to initialize Wine helper buffer"` — shared-memory handshake
- `linux_x64_x86`, `linux_x86_x64` — architecture tags

**EAC-EOS officially supports running under Wine (Proton)** — this is
the mechanism that makes Fortnite playable on Steam Deck and Linux
without native binaries.

## Crypto stack (statically linked OpenSSL)

Unlike svc.exe (which uses Schannel), the Fortnite launcher uses
**statically-linked OpenSSL**:

- `sha256WithRSAEncryption`, `sha1WithRSAEncryption`
- `dhSinglePass-cofactorDH-sha256kdf-scheme` (Diffie-Hellman key agreement)
- `dhSinglePass-stdDH-sha256kdf-scheme`
- `pkey_siphash_init`, `siphash key` (SipHash)
- `CMS_digest_verify`, `cms_Receipt_verify` (CMS signature verification)

## Embedded certificate chain

The launcher embeds X.509 certificates in `.rdata`:
- Format: `-----BEGIN CERTIFICATE-----` / `-----END CERTIFICATE-----`
- Includes: `DigiCert Trusted Root G4` (C=US, O=DigiCert Inc,
  OU=www.digicert.com)
- Purpose: Linux code-signing verification backup when system cert
  store is broken

Code signing: `~Code signature EasyAntiCheat OyEpic Games, Inc.# DigiCert Trusted Root G4`

## Telemetry

Same 2 Epic datarouter URLs as svc.exe, but with LAUNCHER AppIDs:

- EOS SDK: `AppID=EOSSDK.AntiCheatExt.Launcher` (vs `.Service` in svc.exe)
- Legacy: `AppID=easyanticheat` (shared)

## User agents

- `Easy Anti-Cheat EOS Bootstrapper/2.0.0`

## Semaphore name

- `EasyAntiCheatLauncherSemaphore` — single-instance Windows semaphore

## Signature override

String: `"Module signature verification failed but is being overridden by '%s'"`

Suggests a config/environment-variable override exists to bypass the
module signature check. The name of the overriding mechanism is a
format argument — possibly `eac_allow_unsigned` or similar
command-line/env flag.

## Architecture

Fortnite's EAC integration flow:

```
Player launches Fortnite
  ↓
FortniteBootstrapper.exe
  ↓
FortniteClient-Win64-Shipping_EAC_EOS.exe (THIS BINARY)
  ↓ Downloads modules from
  https://modules-cdn.eac-prod.on.epicgames.com/modules/prod-fn/62a.../windows_x64
  ↓ Verifies CMS signatures via OpenSSL
  ↓ Acquires EasyAntiCheatLauncherSemaphore (single-instance)
  ↓ Calls into EAC runtime
  ↓ Launches FortniteClient-Win64-Shipping.exe (real game, 508 MB)
```

## Comparison to svc.exe (the installed EAC service)

| Property | svc.exe (installed) | FortniteClient-...EAC_EOS.exe |
|----------|---------------------|-------------------------------|
| Machine | I386 (32-bit) | x86-64 |
| Size | 1 MB | 5.2 MB |
| Role | Installer + Service | Bootstrapper + Launcher |
| User-Agent | Service/1.5.9 | Bootstrapper/2.0.0 |
| TLS | Schannel | OpenSSL (statically linked) |
| Wine support | No | Yes (dedicated code path) |
| Imports | 245 | 411 |

## Files analyzed in this window

- `fortnite_side/FortniteClient-Win64-Shipping_EAC_EOS.exe` (5.2 MB, copied)
- `fortnite_side/DefaultSettings.json`
- `fortnite_side/Settings.json`
