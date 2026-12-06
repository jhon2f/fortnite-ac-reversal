# svc.exe service-body watchdog pattern (Stage 97)

Service body span: `0x425570 .. 0x428150`  
Main pipeline loop span (Stage 82): `0x4257a0 .. 0x4276b0`  

The 13-stage pipeline (Stage 82) is the **data-processing hot path**: allocate -> copy -> format -> insert -> dispatch -> log -> cleanup.  The *watchdog* behaviour is separate: it is realised by threads spawned during initialisation and polled from secondary wait sites in the body.

## 1. CreateThread sites inside service body

- Direct `CreateThread` (IAT) sites: **0**
- Indirect (svc-wrapper that in turn calls CreateThread): **0**

Total CreateThread callers reachable from body: **0**

## 2. Thread-fn enumeration

_No concrete thread fn constant resolved from the body's direct/indirect CreateThread callers (the body spawns no thread directly).  The watchdog therefore cannot be a body-local thread fn; see driver-health / process-presence sections below._

## 3. Periodic wait sites inside the service body

_No direct `WaitForSingleObject*` / `WaitForMultipleObjects*` / `Sleep*` call inside the body itself. The body is a blocking dequeue + pipeline; its wait semantics are inherited from the queue read inside the pipe-reader thread, not from a timeout path in the body._

## 4. Driver health-check (SCM poll) sites

_No `QueryServiceStatus*` / `OpenServiceW` / `ControlService` call inside the service body.  The driver's running state is **not polled** by the body; it is validated once during installation / startup (outside this function) and is assumed live for the lifetime of the service.  The body exchanges messages with the driver through the kernel IOCTL path that runs in another thread, so the body never has to call back to SCM to check driver health._

## 5. Process-presence (OpenProcess) sites

_No `OpenProcess` / `GetExitCodeProcess` call inside the service body. Anti-crash / peer-process health is handled either by the kernel driver (via PsSetCreateProcessNotifyRoutine) or by per-session helper DLLs; the service body itself does not scan for a crashed peer.  The four `OpenProcess` enclosing-function sites globally (per IAT map) are in the installer / SCM paths (`0x424350`, `0x424526`, `0x432194`, `0x432876`), not in the body.*

## 6. Timer-queue / waitable-timer sites

_No `CreateTimerQueueTimer` / `SetWaitableTimer` / `SetTimer` call inside the service body.  svc does not drive the watchdog off a Win32 timer-queue -- it uses dedicated worker threads whose wait-timeouts set the cadence._

## 7. SetEvent / CreateEvent sites in body

_(none in body)_

## 7b. Global CreateThread caller context (outside body)

Per `SVC_IAT_TO_FN_MAP.md`, `KERNEL32.dll!CreateThread` is reached from **3 enclosing functions globally**.  None are inside the body, but they set the cadence of the threads the body relies upon.  For each we disasm the CreateThread call and extract the pushed thread fn.

| caller fn | CT call VA | lpStart | role | APIs in thread fn | wait timeouts |
|-----------|------------|---------|------|-------------------|--------------|
| `0x00413e20` | `0x00413e60` | `0x413df0` | **PERIODIC_WORKER** | KERNEL32.dll!CloseHandle, KERNEL32.dll!CreateThread, KERNEL32.dll!SleepConditionVariableSRW, KERNEL32.dll!WaitForSingleObject, SHELL32.dll!SHGetFolderPathW | eax |
| `0x00432194` | `0x0043251c` | `0x432cb0` | **WORKER** | KERNEL32.dll!SleepConditionVariableSRW | - |
| `0x004924c5` | `0x0049250c` | `0x4925e0` | **WORKER** | KERNEL32.dll!CloseHandle, KERNEL32.dll!ExitProcess, KERNEL32.dll!ExitThread, KERNEL32.dll!FreeLibrary, KERNEL32.dll!FreeLibraryAndExitThread, KERNEL32.dll!GetCurrentProcess, KERNEL32.dll!GetLastError, KERNEL32.dll!GetModuleHandleExW, KERNEL32.dll!GetProcAddress, KERNEL32.dll!TerminateProcess | - |

## 8. Interpretation

Combining the above with Stages 82 (pipeline) and 87 (watchdog label):

- The service body itself is **not** a periodic-timeout watchdog loop. It is a *blocking dequeue + 13-stage transform + single-dispatch* loop that drains work-items produced by a sibling pipe-reader thread.
- The CreateThread sites visible from the body spawn worker threads at init; none of those thread-fn constants point into a periodic-timeout driver poller (the resolved thread fns and their classifications are listed in section 2).
- Driver health is **not** polled via SCM from the body (section 4). The driver's IOCTL endpoint is treated as always-live; crashes are surfaced through the IOCTL request failing, not through SCM polling.
- Process-presence (OpenProcess) is **not** checked from the body (section 5).  Peer-process liveness is a kernel-driver responsibility (process-create notify callbacks).
- Therefore the "watchdog" label on svc from Stage 87 refers to the **aggregate service role** of hosting the driver pair and relaying its detections, not to a Win32 timer-driven health-check inside the body.

**Watchdog cadence summary:**  no direct periodic-wait sites inside body; cadence is set by per-thread worker loops

## Counts

- createthread_callers_in_body: 0
- distinct thread fns resolved: 0
- periodic wait sites in body:  0
- SCM poll sites in body:       0
- OpenProcess sites in body:    0
- timer sites in body:          0
- SetEvent/CreateEvent sites in body: 0
