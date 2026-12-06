# EAC Dossier Corrections v3 — svc.exe is 32-bit I386

Prior analysis treated `EasyAntiCheat_EOS.exe` (the service) as x86-64.
It is **32-bit (I386)**. This invalidated stage19 deep analysis of svc
and produced empty string extractions.

---

## Correction V3-1 — svc.exe architecture

**Verified via pefile**:
```
FILE_HEADER.Machine = 0x14c   (IMAGE_FILE_MACHINE_I386)
ImageBase           = 0x400000
```

All prior analysis used CS_MODE_64 (x86-64). Rescan with CS_MODE_32:

- **Prior count**: 2,730 functions (via x64 prologue-scan — half were false)
- **Corrected count**: **5,236 functions** (via 32-bit prologue-scan)
- **Prior strings**: 0 (x64 `lea [rip+disp]` pattern doesn't exist in 32-bit)
- **Corrected strings**: **835 unique strings referenced**
- **IAT symbols used**: 215 distinct imports (out of 245 total IAT)

## Correction V3-2 — svc IAT usage profile

Top IAT consumers:

| Symbol                                 | Fns using it |
|----------------------------------------|---------------|
| `KERNEL32!GetLastError`                | 79            |
| `KERNEL32!CloseHandle`                 | 26            |
| `KERNEL32!GetProcAddress`              | 16            |
| `KERNEL32!FreeLibrary`                 | 14            |
| `KERNEL32!CreateFileW`                 | 13            |
| `WS2_32!WSAGetLastError`               | 12            |
| `KERNEL32!Sleep`                       | 10            |
| `KERNEL32!SetLastError`                | 10            |
| `KERNEL32!EnterCriticalSection`        | 9             |
| `KERNEL32!LeaveCriticalSection`        | 9             |
| `KERNEL32!DeleteCriticalSection`       | 8             |
| `KERNEL32!GetCurrentProcess`           | 8             |
| `ADVAPI32!CloseServiceHandle`          | 8             |
| `KERNEL32!SetFileAttributesW`          | 8             |
| `ADVAPI32!RegCloseKey`                 | 8             |
| `KERNEL32!MultiByteToWideChar`         | 7             |
| `KERNEL32!WriteFile`                   | 7             |
| `KERNEL32!IsProcessorFeaturePresent`   | 7             |
| `KERNEL32!GetLocaleInfoW`              | 7             |
| `KERNEL32!LoadLibraryW`                | 6             |
| `ADVAPI32!RegOpenKeyExW`               | 6             |
| `WS2_32!closesocket`                   | 6             |
| `ADVAPI32!OpenSCManagerW`              | 5             |

Architectural signal:

- **Heavy networking**: WS2_32 Winsock imports (WSAGetLastError, closesocket, etc.) — svc operates a persistent TCP/WinSock socket, correlates with capa's 15 communication capabilities (connect/send/recv/HTTP status).
- **Heavy service management**: full SCM surface (OpenSCManagerW, CloseServiceHandle, CreateServiceW observed elsewhere) — svc both runs as a service AND manages other services.
- **Classic threading**: Critical Section primitives (Enter/Leave/Delete = classic kernel32 mutex) — multithreaded design.
- **Runtime linking (16 GetProcAddress + 6 LoadLibraryW)** — confirms capa's "56 runtime-linking matches" — svc dynamically loads tbs.dll + ncrypt.dll for TPM attestation on-demand.

## Correction V3-3 — svc has 835 plaintext strings

Scan via per-function 32-bit disasm + absolute-address string resolution
in the `0x4b0000..0x4d2000` .rdata range. Previously 0 due to wrong
disasm mode. Now: **835 unique strings referenced from svc .text**.

Strings include:
- Error format strings (for logging)
- Registry subkey paths
- TPM command identifiers
- Epic SDK identifiers
- libcurl-related tags
- Service names
- File paths

Full catalog at `extract/fn_dossier/strings_xref/svc_strings_x86.md`.

## Correction V3-4 — all svc numbers in prior dossiers were wrong

| Field                       | Prior claim | Corrected (32-bit) |
|-----------------------------|-------------|--------------------|
| Function count              | 2,730       | **5,236**          |
| Cluster count               | 1,522       | (needs re-run)     |
| IAT symbols used            | ~245 (raw)  | **215 reachable**  |
| String refs                 | 0           | **835 unique**     |
| Architecture                | x86-64      | **I386 (32-bit)**  |
| Linear disasm insn count    | 6,236       | (CS_MODE_32 TBD)   |

Deep JSON with 32-bit analysis at `extract/fn_dossier/svc_deep_x86.json`.

---

## What stays the same for svc

- The 245 total IAT symbols listed in `MASTER_INDEX.md` is correct —
  IAT parsing works regardless of machine type.
- capa findings for svc stand — capa auto-detected PE as 32-bit.
- Plaintext endpoints (`api.epicgames.dev/telemetry/...`,
  `datarouter.ol.epicgames.com`) still extracted correctly.
- 4 GUIDs found in svc still valid.

## Mixed-architecture EAC map

| Binary               | Machine        | Scheme                              |
|----------------------|----------------|-------------------------------------|
| `EasyAntiCheat_EOS.sys` | x86-64 (0x8664) | AMD64 kernel driver                 |
| `EasyAntiCheat_EOS.dll` | x86-64 (0x8664) | b.dll agent — 64-bit, 0 IAT        |
| `EasyAntiCheat.packed (1).dll` | x86-64 (0x8664) | a.dll launcher — 64-bit, 31 IAT |
| `EasyAntiCheat_EOS.exe` | **I386 (0x14c)** | **svc service — 32-bit**, 245 IAT  |

**Why svc is 32-bit:** installer/service compatibility. Windows'
32-bit SCM API has to run under WOW64 on 64-bit systems; a 32-bit
service still fully works on all supported Windows builds and avoids
the pain of separate per-architecture builds for the small LocalSystem
broker. The game process itself (x64) loads the a.dll/b.dll pair which
are 64-bit; the service brokering happens cross-architecture via named
pipes + shared sections.
