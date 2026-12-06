# EAC Runtime Capture — 2026-12-05

## Capture method
- WPR GeneralProfile (`wpr -start GeneralProfile -filemode`)
- Duration: ~3 minutes (Fortnite launch → lobby → HWID kick)
- Output: `traces/EAC_Runtime_Trace.etl` (3.6 GB)
- Parsed with `runbook/10-parse-etl-targeted.ps1`

## Process launch chain
```
EpicGamesLauncher.exe
  └── FortniteBootstrapper.exe
        └── FortniteLauncher.exe
              └── FortniteClient-Win64-Shipping_EAC_EOS.exe
                    └── FortniteClient-Win64-Shipping.exe
```
- `EasyAntiCheat_EOS.exe` runs as a service (parent `services.exe`).

## EAC file system footprint

### Installed service/driver
- `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe`
- `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys`

### Per-game EAC directory
- `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\`
  - `settings.json`
  - `SplashScreen.png`
  - `Localization\en_us.cfg`
  - `Certificates\base.bin`
  - `Certificates\base.cer`
  - `Certificates\runtime.conf`

### Runtime/user data
- `C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\`
  - `anticheatlauncher.log`
  - `anticheatlauncher-backup-*.log`
  - `easyanticheat_x64.eac.metadata`
- `C:\Windows\SysWOW64\config\systemprofile\AppData\Roaming\EasyAntiCheat\service.log`

### Other artifacts
- `C:\Windows\Prefetch\EASYANTICHEAT_EOS.EXE-10518D68.pf`

## Bootstrapper log excerpt
From `anticheatlauncher.log`:
```
[07:31:51:630] Connecting to URL: https://modules-cdn.eac-prod.on.epicgames.com/modules/prod-fn/62a9473a2dca46b29ccf17577fcf42d7/win64
[07:31:51:716] Connect result: No error (0) Response Code: 304 Destination IP: 13.35.78.67
[07:31:51:716] No update needed.
[07:31:53:844] Launcher finished with: 301, 'Easy Anti-Cheat successfully loaded in-game'.
[07:31:53:844] Successfully initialized the Easy Anti-Cheat module, waiting for game window to become visible.
[07:32:00:447] The game window has become visible, the bootstrapper will leave the visible state.
[07:34:51:219] Terminating with: 0.
```

## Network endpoints (from earlier netsh capture)
| Proto | Endpoint | PTR / Owner | Notes |
|---|---|---|---|
| UDP | `74.125.247.128:3478` | Google | STUN/TURN for EOS/lobby |
| TCP | `3.167.37.97:443` | CloudFront iad61 | Epic/EAC CDN |
| TCP | `18.67.76.128:443` | CloudFront iad89 | Epic/EAC CDN |
| TCP | `23.10.105.193:443` | Akamai | Epic CDN |
| TCP | `104.18.16.93:443` | Cloudflare | Epic/EAC API |
| UDP | `3.237.168.28:9083` | AWS us-east-1 | Fortnite game server |
| UDP | `3.237.168.28:15083` | AWS us-east-1 | Fortnite game server |

## Notes
- Registry and minifilter summaries were empty because GeneralProfile does not enable those providers with process filtering.
- To capture registry/minifilter specifically, a custom WPR profile with `Registry` and `Minifilter` keywords is required.
