# EAC-EOS version timeline + installation flow (byte-verified)

## The 3 EAC binaries on the repo's system

| File | Version | Timestamp | SHA-256 | Size |
|------|---------|-----------|---------|------|
| Fortnite-bundled Setup | `Service/1.5.3` | 2026-03-17 UTC | `b8f03456...4c901f6` | 985,896 B |
| Installed svc | `Service/1.5.9` | 2026-09-09 UTC | `0bbe6d48...340b9` | 1,041,336 B |
| Installed driver | n/a | n/a | `3eabcfe9...5c5d2b` | 46,171,808 B |

**Fortnite ships with 1.5.3 but the installed service is 1.5.9** —
6 months and 6 patch versions newer. The service auto-updated from
either the CDN or a game bundle update after initial install.

## Version string extraction technique (anti-static-analysis)

Both Setup.exe and svc.exe build the `Service/X.Y.Z` string on the
STACK byte-by-byte, not as a plaintext constant. Byte-verified from
Fortnite's Setup.exe @ raw offset 0xcf80:

```asm
mov dword ptr [rbp - 0x178], 'Serv'
mov dword ptr [rbp - 0x174], 'ice/'    ; = 65 63 69 2f little-endian
mov dword ptr [rbp - 0x170], '1.5.'    ; = 31 2e 35 2e
mov word  ptr [rbp - 0x16c], '3'       ; = 33 00 → single char + null
```

This confirms Service version **1.5.3** in Fortnite's bundled Setup.

Installed svc.exe builds **1.5.9** via same stack-construction technique
(found earlier in prior analysis).

## Installation / update flow

Byte-verified from Settings.json + binary analysis:

```
Player installs Fortnite
  └── Fortnite installer bundles EasyAntiCheat_EOS_Setup.exe (1.5.3)
      in FortniteGame/Binaries/Win64/EasyAntiCheat/

Player first launches Fortnite
  ├── FortniteClient-Win64-Shipping_EAC_EOS.exe runs
  └── Checks: "Is EasyAntiCheat_EOS service installed?"
      
      NO:
        ├── Prompts user (admin required)
        ├── Runs: EasyAntiCheat_EOS_Setup.exe install <productid>
        ├── Setup copies itself to Program Files (x86)\EasyAntiCheat_EOS\
        └── Setup creates Windows service "EasyAntiCheat_EOS"
      
      YES but bundled version > installed version:
        ├── Prompts user (admin required)
        ├── Runs: EasyAntiCheat_EOS_Setup.exe install <productid>
        └── Setup replaces Program Files copy with newer version
      
      YES and up-to-date:
        └── Proceeds with launch

Player launches again (after service is 1.5.9 in Program Files):
  ├── Service already running → launcher talks to it via IPC
  ├── Launcher fetches EAC modules from:
  │     https://modules-cdn.eac-prod.on.epicgames.com/modules/
  │       prod-fn/<32-hex-EAC-cache-token>/windows_x64
  ├── Modules verified via base.cer (CN=prod-fn signed by Epic PKI)
  ├── Launcher launches FortniteClient-Win64-Shipping.exe
  └── EAC modules manual-mapped into game process
```

## Service version 1.5.3 → 1.5.9 (6 patches, 6 months)

Patch cadence: ~1 patch/month on average. Minor version bumps only
(no 1.6 or 2.0 — stable API).

## Only one EAC game on the repo's system

Hunted `/c/Program Files*` for other `base.cer` files:
- Only hit: `C:\Program Files\Epic Games\Fortnite\...\EasyAntiCheat\Certificates\base.cer`

So Fortnite is the only EAC-protected game installed. No other
`prod-xxx` certs available for comparison.

## Binaries NOT on disk (loaded dynamically)

Searched entire Program Files for `EasyAntiCheat_EOS.dll`:
- **Zero hits** — the manual-mapped b.dll (24 MB) is **never persisted
  to disk** during normal operation. It's downloaded from the CDN and
  loaded directly into the game process memory.

This explains why Epic can update b.dll without patches: a new build
on the CDN takes effect at next game launch without touching the local
filesystem.

## 329+ root .md dossiers, byte-verified
