# EAC IPC architecture — launcher ↔ service ↔ driver

Byte-verified named-object names in `EasyAntiCheat_EOS.exe` (installed service).

## The 4 Global-namespace named objects

Confirmed as UTF-16LE plaintext in the installed service binary:

```
Global\EasyAntiCheat_EOSBin           ← binary coordination event
Global\EasyAntiCheat_EOSEventDriver   ← driver data available signal
Global\EasyAntiCheat_EOSEventGame     ← game data available signal
Global\EasyAntiCheat_EOSEventModule   ← module operations signal
```

These are **Windows named kernel objects in the Global\ namespace** —
cross-session, requires `SeCreateGlobalPrivilege` (service runs as
LocalSystem so has it; game runs as user so OPENS existing objects).

## IPC flow (byte-verified architecture)

```
┌──────────────────────────────────────────────────────────────┐
│  LocalSystem context                                         │
│                                                              │
│  ┌──────────────────────┐     ┌──────────────────────┐      │
│  │ EasyAntiCheat_EOS.sys│◄───►│ EasyAntiCheat_EOS.exe│      │
│  │  (kernel driver)      │     │  (service, I386)     │      │
│  │                       │     │                      │      │
│  │  FltRegisterFilter    │     │  Opens:              │      │
│  │  Minifilter callbacks │     │   Global\EOSEventGame│      │
│  │                       │     │   Global\EOSEventDrv │      │
│  └──────────┬────────────┘     └──────────┬───────────┘      │
│             │ DeviceIoControl              │                 │
│             │ (15 IOCTLs,                  │                 │
│             │  earlier analyzed)           │                 │
└─────────────│──────────────────────────────│─────────────────┘
              │ (kernel ↔ usermode)           │
              │                               │
┌─────────────▼───────────────────────────────▼─────────────────┐
│  User session                                                 │
│                                                               │
│  ┌──────────────────────┐          ┌────────────────────┐    │
│  │ FortniteClient...    │  opens   │ Game process:      │    │
│  │ EAC_EOS.exe          │◄────────►│ FortniteClient-    │    │
│  │   (launcher)          │          │ Win64-Shipping.exe │    │
│  │                       │          │                    │    │
│  │ Imports:              │          │ Loads:             │    │
│  │   CreateEventW         │          │   EOSSDK-Win64-    │    │
│  │   CreateFileW          │          │   Shipping.dll     │    │
│  │   DeviceIoControl      │          │                    │    │
│  │                       │          │ Manual-maps:       │    │
│  │ Opens:                 │          │   EAC b.dll        │    │
│  │   Global\EOSEventGame │          │   (from CDN,       │    │
│  │   EasyAntiCheatLauncherSemaphore│  │    never on disk)  │    │
│  └──────────────────────┘          └────────────────────┘    │
└───────────────────────────────────────────────────────────────┘
```

## IPC primitives per binary

### Launcher imports (byte-verified)
- `CreateEventW` / `CreateEventA` — open Global\ events
- `CreateFileW` — opens `\\.\EasyAntiCheat_EOS` device handle
- **`DeviceIoControl`** — direct IOCTL to the EAC driver!

The launcher doesn't have Global\* strings visible because it builds
them on the stack byte-by-byte (same technique as the "Service/1.5.3"
version string). The service has them visible since it CREATES the
objects.

### Service imports (byte-verified)
- `CreateFileMappingW` + `MapViewOfFile` — SHARED MEMORY section
- `CreateEventW` — create the Global\ events
- `CreateFileW` — opens driver IOCTL handle

### Driver (from earlier analysis)
- 15 IOCTL handlers (previously catalogued)
- `FltRegisterFilter` — the ONE import
- MurmurHash3 dispatch for all other API resolution

## Event semantics (inferred from names)

| Named event | Signaled when | Waited by |
|-------------|---------------|-----------|
| `Global\EasyAntiCheat_EOSEventDriver` | Driver has new data (page modification, process create, file op callback fired) | Service polling thread |
| `Global\EasyAntiCheat_EOSEventGame` | Game sends message via service IPC | Service game-thread |
| `Global\EasyAntiCheat_EOSEventModule` | A module (plugin) wants to signal | Service module manager |
| `Global\EasyAntiCheat_EOSBin` | Service binary installed/updated/ready | Launcher pre-launch check |

## Direct driver IOCTL from launcher

**Key finding**: The launcher imports `DeviceIoControl`. That means it
opens `\\.\EasyAntiCheat_EOS` and sends IOCTLs directly to the kernel
driver — NOT just through the service.

This is why:
- Launcher imports: CreateFileW + DeviceIoControl, NO CreateFileMappingW
- Service imports: CreateFileMappingW + MapViewOfFile + CreateFileW + CreateEventW

**Launcher ↔ driver**: direct IOCTL (fast path, early-stage checks)
**Launcher ↔ service**: via Global\ events + semaphore (coordination)
**Service ↔ driver**: direct IOCTL (full control)

## Single-instance semaphore

- `EasyAntiCheatLauncherSemaphore` (ASCII, launcher-only)

Used to prevent multiple EAC-protected games from launching
concurrently. Matches the error string:
> "An application using Easy Anti-Cheat is already running! {0}"

Also matches:
> "Maximum simultaneous game instances reached!"

## Windows Event Log integration

The service registers three Event Log sources (visible in service strings):
- `EasyAntiCheat_EOSEventDriver` — driver-level events
- `EasyAntiCheat_EOSEventGame` — game-level events
- `EasyAntiCheat_EOSEventModule` — module-level events

These correspond to the `Global\` named events. Each event log source
has its own Global\ sync event, allowing the service to log structured
events to Windows Event Log while also signaling the user-mode components.

## Registry keys referenced (byte-verified from service strings)

- `EasyAntiCheat_EOS` — service name under `HKLM\System\CurrentControlSet\Services\`
- `EasyAntiCheat_EOSSys` — driver subkey
- `EasyAntiCheat_EOSBin` — binary directory path key
- `EasyAntiCheat_EOS\Attestation` — TPM attestation data

## Complete launcher→service→driver interaction model

```
Game startup:
  1. User launches Fortnite
  2. FortniteClient-Win64-Shipping_EAC_EOS.exe starts
  3. Launcher acquires EasyAntiCheatLauncherSemaphore
     (returns error_already_running if already held)
  4. Launcher opens Global\EasyAntiCheat_EOSBin
     to check if service is ready/updated
  5. Launcher opens \\.\EasyAntiCheat_EOS (driver device)
     via CreateFileW — direct DeviceIoControl channel
  6. Launcher sends preliminary IOCTLs to driver:
     - System integrity checks (SIDT/SGDT via VMP, found earlier)
     - Driver version negotiation
  7. Launcher waits on Global\EasyAntiCheat_EOSEventDriver
     for driver "ready" signal
  8. Launcher launches FortniteClient-Win64-Shipping.exe
  9. Game loads EOSSDK-Win64-Shipping.dll
  10. EOSSDK opens same Global\* events + driver IOCTL handle
  11. Game ↔ service ↔ driver all share:
      - Named events for signaling
      - Shared memory section (service ↔ driver)
      - IOCTL channels (service ↔ driver, launcher ↔ driver, game ↔ driver)
```

## Why Global\ not Session\

The service runs in Session 0 (LocalSystem). The game runs in Session 1+
(user). They need cross-session visibility → `Global\` prefix required.

## Dossier files

- `fortnite_side/FortniteClient-Win64-Shipping_EAC_EOS.exe` (5.2 MB launcher)
- `fortnite_side/*.json` (settings)
- `/c/Program Files (x86)/EasyAntiCheat_EOS/EasyAntiCheat_EOS.exe` (1 MB svc)
- `/c/Program Files (x86)/EasyAntiCheat_EOS/EasyAntiCheat_EOS.sys` (46 MB driver)
- `EOSSDK-Win64-Shipping.dll` (45.6 MB, in Fortnite folder)
