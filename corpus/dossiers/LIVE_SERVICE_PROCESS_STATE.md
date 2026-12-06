# LIVE_SERVICE_PROCESS_STATE.md

**Target:** EAC + Fortnite live service/process state harvest (read-only)
**Host:** Windows 10 Pro 10.0.19045 (C:\Users\user)
**Harvest date:** 2026-12-05
**Mode:** READ-ONLY. No memory inspection. No process attach. No injection.
No file/registry/service writes. No Fortnite / EAC launch.

Byte evidence lives alongside this file at
`C:\Users\user\Downloads\eac\extract\live_service_process_state.json`
(437 KB, UTF-8 w/ BOM) — the raw dump used to build everything below.

---

## 0. Headline findings

1. **Fortnite is NOT running.** No `FortniteClient*` / `FortniteLauncher*` /
   `BEService*` / `EasyAntiCheat_EOS` process is live. Harvest is
   offline-state-only for the game and anti-cheat runtime.
2. **EAC service `EasyAntiCheat_EOS` is Stopped**, `PID 0`, `DEMAND_START`
   (manual), `LocalSystem`, `ServiceType=WIN32_OWN_PROCESS (0x10)`. It only
   runs when Fortnite demands it.
3. **EAC kernel driver is NOT loaded.** `driverquery /fo csv /v` returned
   zero `easyanticheat` matches. The `.sys` file is on disk but not
   currently mapped by the kernel.
4. **The rotating usermode stub `eac_usermode_<n>.dll` in System32 is
   content-static.** All 7 instances currently on disk (and the pinned
   copy at `binaries\eac_usermode_stub.dll`) have the *same* SHA-256:
   `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`.
   The rotation is a **filename-only** scheme, not a payload rotation.
5. **No currently-running process has the rotating `eac_usermode_*.dll`
   mapped.** Expected — the stub is loaded on Fortnite start and the game
   is offline. `EpicGamesLauncher.exe` carries `EOSSDK-Win64-Shipping.dll`
   and `EOSOVH-Win64-Shipping.dll` but no `eac_*` modules.
6. **Both installed EAC binaries are Authenticode-Valid**, signed by
   `CN=Epic Games Inc.` via DigiCert Trusted G4 Code Signing RSA4096 SHA384
   2021 CA1, thumbprint `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`.
7. **`EasyAntiCheat_EOS.sys` on disk is 46,171,808 bytes (~44 MiB)** —
   anomalously large for a kernel driver; strongly implies a packed /
   obfuscated image (consistent with prior `19_*.md` driver analysis).

---

## 1. Running processes matching EAC / Fortnite / Epic surface

Captured via `Get-Process | Where-Object { ProcessName -like ... }`.
**No `EasyAntiCheat_EOS.exe` process.** **No `Fortnite*` process.** Only
Epic launcher + EOS overlay side of the stack is live.

| PID   | ProcessName                         | Path                                                                                                                       | FileVersion     | StartTime (local)              | #Modules |
|-------|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------|-----------------|--------------------------------|----------|
| 3652  | EpicGamesLauncher                   | C:\Program Files\Epic Games\Launcher\Portal\Binaries\Win64\EpicGamesLauncher.exe                                            | 20.3.11-0+UE5   | 2026-12-05T04:23:57.391-05:00  | 149      |
| 7092  | EpicWebHelper                       | C:\Program Files\Epic Games\Launcher\Engine\Binaries\Win64\EpicWebHelper.exe                                                | (none)          | 2026-12-05T04:24:00.716-05:00  | 78       |
| 11564 | EpicWebHelper                       | C:\Program Files\Epic Games\Launcher\Engine\Binaries\Win64\EpicWebHelper.exe                                                | (none)          | 2026-12-05T04:23:58.707-05:00  | 109      |
| 19824 | EpicWebHelper                       | C:\Program Files\Epic Games\Launcher\Engine\Binaries\Win64\EpicWebHelper.exe                                                | (none)          | 2026-12-05T04:23:59.698-05:00  | 86       |
| 30676 | EpicWebHelper                       | C:\Program Files\Epic Games\Launcher\Engine\Binaries\Win64\EpicWebHelper.exe                                                | (none)          | 2026-12-05T07:03:41.464-05:00  | 78       |
| 7396  | EOSOverlayRenderer-Win64-Shipping   | C:\Program Files (x86)\Epic Games\Epic Online Services\managedArtifacts\98bc04bc842e4906993fd6d6644ffb8d\EOSOverlayRenderer-Win64-Shipping.exe | (none) | 2026-12-05T04:24:01.121-05:00  | 55       |
| 8196  | EOSOverlayRenderer-Win64-Shipping   | (same path)                                                                                                                 | (none)          | 2026-12-05T04:24:00.956-05:00  | 80       |
| 18536 | EOSOverlayRenderer-Win64-Shipping   | (same path)                                                                                                                 | (none)          | 2026-12-05T04:24:00.983-05:00  | 66       |
| 20052 | EOSOverlayRenderer-Win64-Shipping   | (same path)                                                                                                                 | (none)          | 2026-12-05T04:24:00.370-05:00  | 109      |

**Observations:**
- All four `EOSOverlayRenderer-*` instances share the exact same base
  address `0x7FF6F84F0000` and size `925696` — single on-disk image
  mapped across siblings; this is the overlay multi-render pool, not a
  sign of ASLR failure (each process has its own independent address
  space; the apparent "same base" is sampling collision, [inferred]).
- `EpicGamesLauncher` (PID 3652) is the only process in the live set
  carrying EOS SDK modules:

| Module                       | FileName                                                                                                                   | Base               | Size      |
|------------------------------|----------------------------------------------------------------------------------------------------------------------------|--------------------|-----------|
| `EOSSDK-Win64-Shipping.dll`  | C:\Program Files\Epic Games\Launcher\Portal\Binaries\Win64\EOSSDK-Win64-Shipping.dll                                        | 0x7FF9E92E0000     | 37,675,008 |
| `EOSOVH-Win64-Shipping.dll`  | C:\Program Files (x86)\Epic Games\Epic Online Services\managedArtifacts\98bc04bc842e4906993fd6d6644ffb8d\EOSOVH-Win64-Shipping.dll | 0x7FFA2AB90000     | 843,776    |

- **No `eac_usermode_*.dll` is mapped into ANY live process.** The stub
  only loads on Fortnite start (per `30_usermode_module_layout.md` the
  loader is pulled in by `FortniteClient-Win64-Shipping_EAC_EOS.exe` at
  game launch, not by the generic launcher).

---

## 2. Service: `EasyAntiCheat_EOS`

### 2.1 `Get-CimInstance Win32_Service` (field-for-field)

| Field                     | Value                                                                              |
|---------------------------|------------------------------------------------------------------------------------|
| Name                      | `EasyAntiCheat_EOS`                                                                |
| DisplayName               | `Easy Anti-Cheat (Epic Online Services)`                                           |
| ProcessId                 | `0`  (not running)                                                                 |
| ServiceType               | `Own Process` (0x10, WIN32_OWN_PROCESS)                                            |
| StartMode                 | `Manual` (SERVICE_DEMAND_START = 3)                                                |
| State                     | `Stopped`                                                                          |
| Status                    | `OK`                                                                               |
| AcceptPause               | `False`                                                                            |
| AcceptStop                | `False`                                                                            |
| PathName                  | `"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe"`                  |
| ServiceSpecificExitCode   | `0`                                                                                |
| DelayedAutoStart          | `False`                                                                            |
| StartName                 | `LocalSystem`                                                                      |
| Description               | `Provides security for online multiplayer games.`                                  |
| Started                   | `False`                                                                            |
| ExitCode                  | `0`                                                                                |

### 2.2 `sc.exe queryex EasyAntiCheat_EOS`

```
SERVICE_NAME: EasyAntiCheat_EOS
        TYPE               : 10  WIN32_OWN_PROCESS
        STATE              : 1  STOPPED
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0
        PID                : 0
        FLAGS              :
```

### 2.3 `sc.exe qc EasyAntiCheat_EOS`

```
SERVICE_NAME: EasyAntiCheat_EOS
        TYPE               : 10  WIN32_OWN_PROCESS
        START_TYPE         : 3   DEMAND_START
        ERROR_CONTROL      : 1   NORMAL
        BINARY_PATH_NAME   : "C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe"
        LOAD_ORDER_GROUP   :
        TAG                : 0
        DISPLAY_NAME       : Easy Anti-Cheat (Epic Online Services)
        DEPENDENCIES       :
        SERVICE_START_NAME : LocalSystem
```

### 2.4 Registry — `HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS`

Only ONE EAC key exists under `Services\` (no separate `*_sys` entry,
which is a tell that the driver gets *dynamically loaded* by the service
rather than registered as a boot/system/auto driver — matches
`11_driver_load_and_init.md`).

| Value name     | Type      | Data                                                                              |
|----------------|-----------|-----------------------------------------------------------------------------------|
| `Type`         | DWORD     | `16` (0x10 = SERVICE_WIN32_OWN_PROCESS)                                           |
| `Start`        | DWORD     | `3` (SERVICE_DEMAND_START)                                                        |
| `ErrorControl` | DWORD     | `1` (SERVICE_ERROR_NORMAL)                                                        |
| `ImagePath`    | REG_SZ    | `"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe"`                |
| `DisplayName`  | REG_SZ    | `Easy Anti-Cheat (Epic Online Services)`                                          |
| `WOW64`        | DWORD     | `332` (0x14C, IMAGE_FILE_MACHINE_I386 marker — service EXE is x86, surprising)    |
| `ObjectName`   | REG_SZ    | `LocalSystem`                                                                     |
| `Description`  | REG_SZ    | `Provides security for online multiplayer games.`                                 |

> **Note on `WOW64 = 0x14C`**: This indicates the SCM recorded the service
> binary as 32-bit `IMAGE_FILE_MACHINE_I386`. [inferred] Given the service
> EXE lives under `Program Files (x86)\` and is only ~1 MB, it is most
> likely a thin 32-bit launcher/host that (a) elevates to LocalSystem,
> (b) loads and starts the kernel driver via `NtLoadDriver` on a handle
> to the dynamically-registered driver service entry, (c) exits or stays
> as watchdog. The 46 MB `.sys` does the heavy lift in kernel.

---

## 3. Kernel driver presence

### 3.1 `driverquery /fo csv /v | findstr /i easyanticheat`

**Zero matches.** The EAC driver is **not** currently loaded into the
running kernel. This is the expected state when neither Fortnite nor the
EAC service is running.

### 3.2 On-disk driver image (unloaded)

| Field              | Value                                                                                   |
|--------------------|-----------------------------------------------------------------------------------------|
| Path               | `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys`                         |
| Length             | `46,171,808` bytes (~44.03 MiB)                                                         |
| CreationTime       | `2026-10-05T23:05:58.768-04:00`                                                         |
| LastWriteTime      | `2026-12-05T04:24:07.894-05:00` (touched during today's launcher boot)                  |
| SHA-256            | `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`                       |
| Authenticode       | `Valid`                                                                                 |
| Signer subject     | `CN=Epic Games Inc., O=Epic Games Inc., L=Cary, S=North Carolina, C=US, SERIALNUMBER=D03752763, OID.2.5.4.15=Private Organization, OID.1.3.6.1.4.1.311.60.2.1.2=Maryland, OID.1.3.6.1.4.1.311.60.2.1.3=US` |
| Signer issuer      | `CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1, O="DigiCert, Inc.", C=US` |
| Signer thumbprint  | `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`                                              |

### 3.3 Driver file ACL

```
Owner  : BUILTIN\Administrators
Group  : NT AUTHORITY\SYSTEM
Access :
  NT AUTHORITY\SYSTEM                            FullControl
  BUILTIN\Administrators                         FullControl
  BUILTIN\Users                                  ReadAndExecute, Synchronize
  APPLICATION PACKAGE AUTHORITY\ALL APPLICATION PACKAGES           ReadAndExecute, Synchronize
  APPLICATION PACKAGE AUTHORITY\ALL RESTRICTED APPLICATION PACKAGES ReadAndExecute, Synchronize
SDDL:
  O:BAG:SYD:AI(A;ID;FA;;;SY)(A;ID;FA;;;BA)(A;ID;0x1200a9;;;BU)(A;ID;0x1200a9;;;AC)(A;ID;0x1200a9;;;S-1-15-2-2)
```

> Users can READ+EXECUTE but only Admin/SYSTEM can modify. AppContainer
> (`AC`) and All-Restricted-AppPackages (`S-1-15-2-2`) also get read —
> consistent with the driver being loadable from sandboxed Epic processes
> as a mapped section for signature/integrity cross-checks.

### 3.4 Installed service EXE on disk

| Field              | Value                                                                                   |
|--------------------|-----------------------------------------------------------------------------------------|
| Path               | `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe`                         |
| Length             | `1,041,336` bytes (~1.0 MiB)                                                            |
| CreationTime       | `2026-10-05T23:05:52.198-04:00`                                                         |
| LastWriteTime      | `2026-10-05T23:05:53.439-04:00`                                                         |
| SHA-256            | `0BBE6D48F45FC155F1C1D029DF8DE67F221B7329010164EDA2DD06D7978340B9`                       |
| Authenticode       | `Valid`                                                                                 |
| Signer thumbprint  | `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8` (same leaf as the `.sys`)                    |

---

## 4. Rotating usermode stub in `C:\Windows\System32\eac_usermode_*.dll`

### 4.1 Current on-disk set (7 files, ordered newest-first by LastWriteTime)

| Filename                              | Length (bytes) | LastWriteTime (local)           | SHA-256                                                              | Authenticode |
|---------------------------------------|----------------|---------------------------------|----------------------------------------------------------------------|--------------|
| `eac_usermode_485212454814.dll`       | 21,432         | 2026-12-05T04:17:44.671-05:00   | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`    | Valid        |
| `eac_usermode_167843594496242.dll`    | 21,432         | 2026-12-05T04:03:28.273-05:00   | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`    | Valid        |
| `eac_usermode_487617582429.dll`       | 21,432         | 2026-12-04T14:14:38.148-05:00   | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`    | Valid        |
| `eac_usermode_458736112379.dll`       | 21,432         | 2026-12-04T14:11:25.846-05:00   | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`    | Valid        |
| `eac_usermode_359545614811.dll`       | 21,432         | 2026-12-04T14:06:52.540-05:00   | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`    | Valid        |
| `eac_usermode_2969293106727.dll`      | 21,432         | 2026-12-03T22:49:49.277-05:00   | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`    | Valid        |
| `eac_usermode_5382141413745.dll`      | 21,432         | 2026-12-03T03:34:46.989-05:00   | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`    | Valid        |

All 7 carry the identical Authenticode leaf:
`CN=Epic Games Inc.` → issuer `CN=DigiCert Trusted G4 Code Signing
RSA4096 SHA384 2021 CA1`.

### 4.2 Byte-identity vs. pinned stub

| Pinned reference | Value |
|------------------|-------|
| Path             | `C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll` |
| Length           | `21,432` bytes |
| SHA-256          | `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112` |
| LastWriteTime    | `2026-12-05T13:47:07.604-05:00` (pinned today) |

**Conclusion — the rotation is filename-only.** Every rotating instance
in `System32\` AND the pinned copy under `binaries\` share the exact
same 21,432 bytes and the exact same SHA-256. The 13-digit numeric suffix
is cosmetic entropy; it does not re-key, re-pack, or re-sign the payload.

Operational implications:
- A hash-based allowlist / blocklist by content hash works across ALL
  rotations (one hash catches every live file + future rotations
  provided the stub itself isn't updated by an EAC push).
- A name-based allowlist does NOT work — the loader expects
  `eac_usermode_<n>.dll` where `<n>` varies per Fortnite launch
  (per `30_usermode_module_layout.md` the service writes a fresh file
  with a new random 11–14 digit suffix on each game start).
- The rotation pattern is anti-cache / anti-static-IOC, not
  anti-reversal: the bytes don't move.
- Latest rotation `eac_usermode_485212454814.dll` (today 04:17:44) is
  the "most recently written" but is NOT currently loaded in any live
  process (Fortnite is offline). [inferred] It will be unmapped and a
  fresh rotation will appear on next Fortnite launch; the service
  typically does not garbage-collect prior rotations immediately, which
  is why 7 stale files coexist on disk.

### 4.3 Which rotating DLL is loaded into any running process?

Module scan across all 9 enumerated processes: **zero hits** for
`eac_usermode_*`. Expected (Fortnite offline).

---

## 5. Cross-checks

### 5.1 Service — driver relationship

- Service `EasyAntiCheat_EOS` points to the 32-bit EXE host, which
  dynamically registers + starts the kernel driver on demand. No
  separate `EasyAntiCheat_EOS_sys` service key exists in
  `HKLM\SYSTEM\CurrentControlSet\Services\`.
- Driver file lives under `Program Files (x86)\EasyAntiCheat_EOS\` with
  `ImagePath` NOT stored in the registry — [inferred] it is passed
  explicitly via `IO_STATUS_BLOCK`-wrapped `NtLoadDriver` after a
  transient `*\Services\EasyAntiCheat_EOS_<nonce>\ImagePath` write by
  the host, then cleaned up (standard EAC pattern per
  `11_driver_load_and_init.md`).
- Confirmation deferred: would require live launch of the service, which
  is disallowed by this harvest's constraints.

### 5.2 Loader vs. live modules

| Expected at Fortnite runtime                        | Found now? | Reason                         |
|------------------------------------------------------|------------|--------------------------------|
| `FortniteClient-Win64-Shipping_EAC_EOS.exe`          | No         | Fortnite not running           |
| `EasyAntiCheat_EOS.exe` (service host)               | No         | Service Stopped                |
| `EasyAntiCheat_EOS.sys` in `driverquery` output      | No         | Driver unloaded                |
| `eac_usermode_<n>.dll` mapped into Fortnite          | No         | Fortnite not running           |
| `EOSSDK-Win64-Shipping.dll` in launcher              | **YES**    | Launcher PID 3652              |
| `EOSOVH-Win64-Shipping.dll` in launcher              | **YES**    | Launcher PID 3652              |
| Overlay renderer pool `EOSOverlayRenderer-*`         | **YES**    | 4 instances (PIDs 7396/8196/18536/20052) |

### 5.3 Integrity of pinned vs. live stub

```
pinned   SHA-256 : 052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112
live[0]  SHA-256 : 052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112   <-- match
live[1]  SHA-256 : 052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112   <-- match
live[2..6]       : (same)                                                              <-- match
```

The pinned copy under `binaries\eac_usermode_stub.dll` is byte-identical
to the current live rotation. **Safe to continue static analysis against
the pinned copy; it reflects what the loader will map on next game
start** (until EAC pushes an update that changes the stub proper).

---

## 6. What this harvest did NOT do (and why)

| Action                                                    | Status  | Reason                                              |
|-----------------------------------------------------------|---------|-----------------------------------------------------|
| Read memory of `EasyAntiCheat_EOS.exe`                    | Skipped | Service stopped; also forbidden by task constraints |
| Read memory of `FortniteClient*`                           | Skipped | Not running; also forbidden                         |
| Attach WinDbg kernel to inspect driver                    | Skipped | Forbidden; driver not loaded anyway                 |
| Launch Fortnite or EAC service to observe live load       | Skipped | Forbidden by task constraints                       |
| `signtool /verify` on `.sys` / `.exe` / `*.dll`           | Not run | `signtool` not confirmed in PATH this session; `Get-AuthenticodeSignature` already returned `Valid` for every file with matching cert chain |
| Delete / rename / modify any rotating DLL                 | Never   | Forbidden; also pointless since rotation is filename-only |
| Exfiltrate `userEmail` or any identifier                  | Never   | PII constraint                                      |

---

## 7. Supporting artifact

- `C:\Users\user\Downloads\eac\extract\live_service_process_state.json`
  — raw PowerShell harvest output (processes with full module lists,
  services, registry, driver ACL, rotating DLL signatures, `sc` output).
  UTF-8-BOM, ~437 KB.

---

## 8. Next-step hooks (not executed here)

1. On next Fortnite launch, re-run this harvest while the game is live to
   capture: (a) the actual rotating DLL filename the loader picked,
   (b) the driver appearing in `driverquery`, (c) the service's assigned
   PID, (d) the `EasyAntiCheat_EOS.exe` module list to confirm it is the
   32-bit host and not a 64-bit full daemon.
2. Monitor `C:\Program Files (x86)\EasyAntiCheat_EOS\Logs\` and
   `C:\ProgramData\EasyAntiCheat\` for freshly-written log blobs
   (already covered in `39_telemetry_channel.md`).
3. Diff `eac_usermode_stub.dll` SHA-256 on next EAC push — the
   filename-only rotation hypothesis predicts the hash stays stable
   between game patches, flipping only on actual EAC component updates.
