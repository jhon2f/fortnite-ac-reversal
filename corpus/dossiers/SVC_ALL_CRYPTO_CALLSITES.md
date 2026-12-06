# svc.exe - all crypto API call sites (via trampolines + direct)

## CryptAcquireContextW (IAT 0x4cc1b4): 3 callsites

- Direct FF 15 calls: 3
- Trampolines found: 0
- Trampoline callers: 0

## CryptCreateHash (IAT 0x4cc1b8): 2 callsites

- Direct FF 15 calls: 2
- Trampolines found: 0
- Trampoline callers: 0

## CryptDecodeObjectEx (IAT 0x4cc2fc): 1 callsites

- Direct FF 15 calls: 1
- Trampolines found: 0
- Trampoline callers: 0

## CryptDestroyHash (IAT 0x4cc1bc): 2 callsites

- Direct FF 15 calls: 2
- Trampolines found: 0
- Trampoline callers: 0

## CryptGenRandom (IAT 0x4cc1c0): 1 callsites

- Direct FF 15 calls: 1
- Trampolines found: 0
- Trampoline callers: 0

## CryptGetHashParam (IAT 0x4cc1c4): 4 callsites

- Direct FF 15 calls: 4
- Trampolines found: 0
- Trampoline callers: 0

## CryptHashData (IAT 0x4cc1c8): 2 callsites

- Direct FF 15 calls: 2
- Trampolines found: 0
- Trampoline callers: 0

## CryptQueryObject (IAT 0x4cc300): 1 callsites

- Direct FF 15 calls: 1
- Trampolines found: 0
- Trampoline callers: 0

## CryptReleaseContext (IAT 0x4cc1cc): 4 callsites

- Direct FF 15 calls: 4
- Trampolines found: 0
- Trampoline callers: 0

## CryptStringToBinaryW (IAT 0x4cc304): 1 callsites

- Direct FF 15 calls: 1
- Trampolines found: 0
- Trampoline callers: 0

## NCryptExportKey (IAT 0x4cc238): 2 callsites

- Direct FF 15 calls: 0
- Trampolines found: 1
  - tramp @ `0x4afe02`
- Trampoline callers: 2
  - `0x4251b4`
  - `0x42520d`

## NCryptFreeObject (IAT 0x4cc23c): 5 callsites

- Direct FF 15 calls: 0
- Trampolines found: 1
  - tramp @ `0x4afdfc`
- Trampoline callers: 5
  - `0x425186`
  - `0x425225`
  - `0x42522d`
  - `0x42539a`
  - `0x4253a2`

## NCryptImportKey (IAT 0x4cc240): 1 callsites

- Direct FF 15 calls: 0
- Trampolines found: 1
  - tramp @ `0x4afdf6`
- Trampoline callers: 1
  - `0x425178`

## NCryptOpenStorageProvider (IAT 0x4cc244): 1 callsites

- Direct FF 15 calls: 0
- Trampolines found: 1
  - tramp @ `0x4afdf0`
- Trampoline callers: 1
  - `0x425113`

