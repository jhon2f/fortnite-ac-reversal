# EAC Every Registry-Key-Path Reference

Generated: 2026-11-23 14:21:59

Byte-grep every PE for registry-key-path substrings (ASCII + UTF-16LE).

| binary | unique registry keys |
|---|---:|
| driver | 1 |
| bdll | 0 |
| adll | 1 |
| eossdk | 5 |
| launcher | 2 |
| svc | 6 |
| **union** | **13** |

## driver — 1 registry keys

- `SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\`

## adll — 1 registry keys

- `Software\Wow6432Node\EasyAntiCheat_EOS`

## eossdk — 5 registry keys

- `SOFTWARE\Epic Games\EOS`
- `SOFTWARE\Epic Games\EOS\MainService`
- `SOFTWARE\Microsoft\Windows NT\CurrentVersion`
- `Software\Microsoft\Cryptography`
- `Software\Microsoft\Windows\Shell\Associations\UrlAssociations\http\UserChoice`

## launcher — 2 registry keys

- `SOFTWARE\Microsoft\Windows NT\CurrentVersion`
- `System\CurrentControlSet\Control\MediaCategories\{%02X%02X%02X%02X-%02X%02X-%02X%02X-%02X%02X-%02X%02X%02X%02X%02X%02X}`

## svc — 6 registry keys

- `SOFTWARE\Microsoft\Windows NT\CurrentVersion`
- `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation`
- `SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys`
- `Services\EasyAntiCheat_EOS\Attestation`
- `Services\Tpm\PlatformQuoteKeys`
- `Software\EasyAntiCheat_EOS`

